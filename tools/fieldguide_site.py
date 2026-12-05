# TerraFormaRoma, by Travelboy22.
# Builds the website version of Liber Coloni (the pack's field guide) into site/, for GitHub Pages.
# Same content as the in-game book (tools/fieldguide/); item icons and names are read from the instance's mod jars
# and the vanilla client jar, so the site is built locally and committed (GitHub's servers don't have the mods).
# The idea follows TerraFirmaCraft's Field-Guide site (github.com/TerraFirmaCraft/Field-Guide); the code is our own.
# Usage: python -I tools/fieldguide_site.py <instance dir> [<vanilla client jar>]
import glob, html, json, os, re, shutil, sys, zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fieldguide  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), 'site')
TFC_GUIDE = 'https://terrafirmacraft.github.io/Field-Guide/en_us/'
DEFAULT_CLIENT = 'D:/atlauncher/libraries/net/minecraft/client/1.21.1/client-1.21.1.jar'


# ---------------------------------------------------------------- assets from jars

class Assets:
    def __init__(self, inst, client_jar):
        self.zips = []
        for p in sorted(glob.glob(os.path.join(inst, 'mods', '*.jar'))):
            try:
                self.zips.append(zipfile.ZipFile(p))
            except zipfile.BadZipFile:
                pass
        if client_jar and os.path.isfile(client_jar):
            self.zips.append(zipfile.ZipFile(client_jar))
        self.index = {}
        for z in self.zips:
            for n in z.namelist():
                if n.startswith('assets/'):
                    self.index.setdefault(n, z)
        kjs = os.path.join(inst, 'kubejs', 'assets')
        self.kjs = kjs
        self.lang = {}
        for n, z in self.index.items():
            if n.endswith('/lang/en_us.json'):
                try:
                    self.lang.update(json.loads(z.read(n).decode('utf-8-sig')))
                except ValueError:
                    pass
        for p in glob.glob(os.path.join(kjs, '*', 'lang', 'en_us.json')):
            with open(p, encoding='utf-8-sig') as f:
                self.lang.update(json.load(f))

    def read(self, path):
        local = os.path.join(self.kjs, *path.split('/')[1:]) if path.startswith('assets/') else None
        if local and os.path.isfile(local):
            with open(local, 'rb') as f:
                return f.read()
        z = self.index.get(path)
        return z.read(path) if z else None

    def name(self, item):
        ns, _, p = item.partition(':')
        for k in (f'item.{ns}.{p.replace("/", ".")}', f'block.{ns}.{p.replace("/", ".")}'):
            if k in self.lang:
                return self.lang[k]
        return p.split('/')[-1].replace('_', ' ').title()

    def _model(self, ref):
        ns, _, p = ref.partition(':') if ':' in ref else ('minecraft', '', ref)
        data = self.read(f'assets/{ns}/models/{p}.json')
        return json.loads(data) if data else None

    def texture(self, item):
        """Best-effort flat icon for an item: its item texture, or a face of its block model."""
        ns, _, p = item.partition(':')
        for cand in (f'assets/{ns}/textures/item/{p}.png', f'assets/{ns}/textures/block/{p}.png'):
            if self.read(cand):
                return cand
        model, seen = self._model(f'{ns}:item/{p}'), 0
        textures = {}
        while model and seen < 8:
            for k, v in model.get('textures', {}).items():
                textures.setdefault(k, v)
            parent = model.get('parent')
            model = self._model(parent) if parent and not parent.startswith('builtin') else None
            seen += 1
        for key in ('layer0', 'all', 'front', 'side', 'top', 'texture', 'particle', 'end'):
            ref = textures.get(key)
            while ref and ref.startswith('#'):
                ref = textures.get(ref[1:])
            if ref:
                tns, _, tp = ref.partition(':') if ':' in ref else ('minecraft', '', ref)
                cand = f'assets/{tns}/textures/{tp}.png'
                if self.read(cand):
                    return cand
        return None


# ---------------------------------------------------------------- text formatting

def fmt(text, here):
    """Patchouli formatting codes to HTML. `here` is the current entry id, for relative links."""
    out, stack, pos = [], [], 0
    root = '../' if here else ''  # entry pages live one folder down (site/<category>/<entry>.html)

    def close_all():
        while stack:
            out.append(stack.pop())

    for m in re.finditer(r'\$\(([^)]*)\)', text):
        out.append(html.escape(text[pos:m.start()]))
        pos = m.end()
        cmd = m.group(1)
        if cmd == '':
            close_all()
        elif cmd in ('br',):
            out.append('<br>')
        elif cmd == 'br2':
            close_all()
            out.append('</p><p>')
        elif cmd in ('li', 'li2'):
            close_all()
            out.append('<br><span class="li%s">&bull; </span>' % ('2' if cmd == 'li2' else ''))
        elif cmd in ('thing', 'item'):
            out.append(f'<span class="{cmd}">')
            stack.append('</span>')
        elif cmd == 'bold':
            out.append('<b>')
            stack.append('</b>')
        elif cmd in ('italic', 'italics', 'o'):
            out.append('<i>')
            stack.append('</i>')
        elif cmd.startswith('l:'):
            target = cmd[2:]
            target, _, anchor = target.partition('#')
            if ':' in target and not target.startswith('patchouli:'):
                ns, _, path = target.partition(':')
                href = (TFC_GUIDE if ns == 'tfc' else '#') + path + '.html'
            else:
                href = root + target.split(':')[-1] + '.html'
            if anchor:
                href += '#' + anchor
            out.append(f'<a href="{html.escape(href)}">')
            stack.append('</a>')
        elif cmd.startswith('#'):
            out.append(f'<span style="color:#{html.escape(cmd[1:])}">')
            stack.append('</span>')
        # unknown codes are dropped
    out.append(html.escape(text[pos:]))
    close_all()
    body = ('<p>' + ''.join(out) + '</p>').replace('<p><br>', '<p>').replace('<p></p>', '')
    return body


# ---------------------------------------------------------------- page rendering

CSS = """
:root{--bg:#f3ead7;--card:#fbf6ea;--ink:#2b1d14;--muted:#6b5a4a;--accent:#8a2a1a;--accent2:#b8862b;--thing:#7a3b10;--line:#d8c7a6}
@media (prefers-color-scheme:dark){:root{--bg:#1d1814;--card:#28211b;--ink:#eadfcb;--muted:#b3a38c;--accent:#e07a5f;--accent2:#d9a441;--thing:#e3a35f;--line:#3d3329}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Georgia,'Times New Roman',serif}
header{background:var(--accent);color:#fbefd6;padding:18px 24px}header a{color:#fbefd6;text-decoration:none}
header h1{margin:0;font-size:28px;letter-spacing:.06em;text-transform:uppercase}header p{margin:4px 0 0;opacity:.85}
.wrap{display:flex;max-width:1200px;margin:0 auto}nav{width:280px;flex:none;padding:18px;border-right:1px solid var(--line);min-height:calc(100vh - 90px)}
nav h3{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--accent2);margin:18px 0 6px}nav a{display:block;color:var(--ink);text-decoration:none;padding:2px 0 2px 6px;border-left:2px solid transparent}
nav a:hover,nav a.on{border-left-color:var(--accent);color:var(--accent)}main{flex:1;padding:24px 32px;max-width:860px}
.page{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:16px 20px;margin:0 0 16px}
.page h2{margin:0 0 6px;font-size:20px;color:var(--accent)}.thing{color:var(--thing);font-weight:bold}.item{color:var(--accent2);font-weight:bold}
a{color:var(--accent)}img.icon{width:32px;height:32px;image-rendering:pixelated;vertical-align:middle;margin-right:8px}
.spot{display:flex;align-items:center;gap:12px;margin-bottom:6px}.spot img{width:48px;height:48px;image-rendering:pixelated}
.recipe{border-left:4px solid var(--accent2);padding-left:12px}.recipe .label{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.cats{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}.cat{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:14px}
.cat h2{margin:0 0 6px;font-size:18px}.cat ul{margin:6px 0 0;padding-left:18px}.note{color:var(--muted);font-size:14px}
#q{width:100%;padding:8px;border:1px solid var(--line);border-radius:4px;background:var(--card);color:var(--ink);font:inherit;margin-bottom:8px}
footer{max-width:1200px;margin:0 auto;padding:16px 24px;color:var(--muted);font-size:13px}
@media (max-width:800px){.wrap{flex-direction:column}nav{width:auto;min-height:0;border-right:0;border-bottom:1px solid var(--line)}main{padding:16px}}
"""

SEARCH_JS = """
const q=document.getElementById('q');if(q){q.addEventListener('input',()=>{const t=q.value.toLowerCase();
document.querySelectorAll('nav a[data-k]').forEach(a=>{a.style.display=a.dataset.k.includes(t)?'':'none'})})}
"""


class Site:
    def __init__(self, assets, cats):
        self.assets, self.cats = assets, cats
        self.icons = {}

    def icon(self, item, depth):
        if item not in self.icons:
            if item.endswith('.png') or '/textures/' in item:
                ns, _, p = item.partition(':')
                src = f'assets/{ns}/{p}' if ':' in item else None
            else:
                src = self.assets.texture(item)
            name = None
            if src:
                data = self.assets.read(src)
                if data:
                    name = re.sub(r'[^a-z0-9_]+', '_', item.lower()) + '.png'
                    os.makedirs(os.path.join(OUT, 'icons'), exist_ok=True)
                    with open(os.path.join(OUT, 'icons', name), 'wb') as f:
                        f.write(data)
            self.icons[item] = name
        name = self.icons[item]
        return f'<img class="icon" src="{"../" * depth}icons/{name}" alt="">' if name else ''

    def nav(self, here, depth):
        r = '../' * depth
        parts = ['<input id="q" placeholder="Search entries">']
        for c in self.cats:
            parts.append(f'<h3>{html.escape(c["name"])}</h3>')
            for e in c['entries']:
                eid = f'{c["key"]}/{e["key"]}'
                on = ' class="on"' if eid == here else ''
                key = html.escape((c['name'] + ' ' + e['name']).lower())
                parts.append(f'<a{on} data-k="{key}" href="{r}{eid}.html">{html.escape(e["name"])}</a>')
        return '\n'.join(parts)

    def frame(self, title, body, here, depth):
        r = '../' * depth
        return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} - Liber Coloni</title><link rel="stylesheet" href="{r}style.css"></head><body>
<header><a href="{r}index.html"><h1>Liber Coloni</h1></a><p>The TerraFormaRoma field guide</p></header>
<div class="wrap"><nav>{self.nav(here, depth)}</nav><main>{body}</main></div>
<footer>TerraFormaRoma by Travelboy22 &middot; <a href="https://github.com/Travelboy22/TerraFormaRoma">Source on GitHub</a> &middot; Mods and their authors: <a href="https://github.com/Travelboy22/TerraFormaRoma/blob/main/MODS.md">MODS.md</a>. The same book is in game: every player gets one on first join, and a lost copy
is crafted from a book and red dye. Some recipes show their full ingredients only in game (EMI).</footer>
<script>{SEARCH_JS}</script></body></html>"""

    def page(self, p, eid):
        depth = 1
        title = f'<h2>{html.escape(p["title"])}</h2>' if p.get('title') else ''
        anchor = f' id="{html.escape(p["anchor"])}"' if p.get('anchor') else ''
        text = fmt(p.get('text', ''), eid) if p.get('text') else ''
        if 'spotlight' in p:
            item = p['spotlight']
            head = (f'<div class="spot">{self.icon(item, depth)}<h2>{html.escape(p.get("title") or self.assets.name(item))}'
                    f'</h2></div>')
            return f'<section class="page"{anchor}>{head}{text}</section>'
        if 'crafting' in p:
            out_item = p.get('output')
            icon = self.icon(out_item, depth) if out_item else ''
            web = fmt(p['web'], eid) if p.get('web') else '<p class="note">See this recipe in game with EMI.</p>'
            return (f'<section class="page recipe"{anchor}>{title}<div class="label">Crafting recipe</div>'
                    f'<div class="spot">{icon}<b>{html.escape(self.assets.name(out_item)) if out_item else ""}</b></div>'
                    f'{web}{text}</section>')
        if 'image' in p:
            ns, _, path = p['image'].partition(':')
            data = self.assets.read(f'assets/{ns}/{path}')
            img = ''
            if data:
                name = re.sub(r'[^a-z0-9_.]+', '_', p['image'].lower())
                os.makedirs(os.path.join(OUT, 'images'), exist_ok=True)
                with open(os.path.join(OUT, 'images', name), 'wb') as f:
                    f.write(data)
                img = f'<img src="{"../" * depth}images/{name}" alt="" style="max-width:100%;image-rendering:pixelated">'
            return f'<section class="page"{anchor}>{title}{img}{text}</section>'
        return f'<section class="page"{anchor}>{title}{text}</section>'

    def build(self):
        if os.path.exists(OUT):
            shutil.rmtree(OUT)
        os.makedirs(OUT)
        with open(os.path.join(OUT, 'style.css'), 'w', encoding='utf-8') as f:
            f.write(CSS)
        open(os.path.join(OUT, '.nojekyll'), 'w').close()
        n = 0
        for c in self.cats:
            os.makedirs(os.path.join(OUT, c['key']), exist_ok=True)
            for e in c['entries']:
                eid = f'{c["key"]}/{e["key"]}'
                body = (f'<h1>{self.icon(e["icon"], 1)}{html.escape(e["name"])}</h1>'
                        f'<p class="note">{html.escape(c["name"])}</p>' + ''.join(self.page(p, eid) for p in e['pages']))
                with open(os.path.join(OUT, c['key'], e['key'] + '.html'), 'w', encoding='utf-8') as f:
                    f.write(self.frame(e['name'], body, eid, 1))
                n += 1
        cards = []
        for c in self.cats:
            items = ''.join(f'<li><a href="{c["key"]}/{e["key"]}.html">{html.escape(e["name"])}</a></li>' for e in c['entries'])
            cards.append(f'<div class="cat"><h2>{self.icon(c["icon"], 0)}{html.escape(c["name"])}</h2>'
                         f'{fmt(c["description"], "")}<ul>{items}</ul></div>')
        landing = fmt(fieldguide.BOOK_JSON['landing_text'], '')
        body = f'<section class="page">{landing}</section><div class="cats">{"".join(cards)}</div>'
        with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(self.frame('Home', body, '', 0))
        return n


if __name__ == '__main__':
    inst = sys.argv[1]
    client = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_CLIENT
    cats = fieldguide.load_categories()
    fieldguide.check_links(cats)
    site = Site(Assets(inst, client), cats)
    n = site.build()
    missing = sorted(k for k, v in site.icons.items() if not v)
    print(f'site: {n} entry pages -> {OUT}' + (f'; no icon for: {", ".join(missing)}' if missing else ''))
