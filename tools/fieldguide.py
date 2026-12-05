# TerraFormaRoma, by Travelboy22.
# Builds the pack's own field guide, "Liber Coloni", from the content modules in tools/fieldguide/.
# The same content feeds two outputs:
#   book: a Patchouli "external" book in the instance's patchouli_books/liber_coloni/ (book.json plus en_us/
#         categories and entries); Patchouli gives it the id patchouli:liber_coloni.
#   site: a static website for GitHub Pages (see tools/fieldguide_site.py).
# Usage: python -I tools/fieldguide.py <instance dir>
#
# Content format (one module per category, sorted by file name):
#   CATEGORY = {'key': 'start', 'name': 'Starting Out', 'icon': 'tfc:...', 'description': '...',
#               'entries': [{'key': 'spawn', 'name': 'Where You Start', 'icon': 'item id', 'pages': [...]}]}
# Pages:
#   {'text': '...', 'title': 'optional'}                      a text page
#   {'spotlight': 'item id', 'title': '...', 'text': '...'}    an item with text
#   {'crafting': 'recipe id', 'text': '...', 'web': '...'}     a crafting recipe; 'web' describes it on the website
#   {'image': 'ns:textures/gui/fieldguide/x.png', 'title': '...', 'text': '...'}
#   any page may carry 'anchor'.
# Text uses Patchouli formatting: $(thing)word$(), $(item)name$(), $(bold), $(br), $(br2), $(li),
# $(l:category/entry)link$() (inside this book) and $(l:tfc:category/entry)link$() (into TFC's field guide).
import importlib.util, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, 'fieldguide')
NS = 'patchouli'  # external books always use Patchouli's namespace
BOOK = 'liber_coloni'

BOOK_JSON = {
    'name': 'Liber Coloni',
    'landing_text': 'The colonist\'s book of $(thing)TerraFormaRoma$(): what this pack changes, how its machines and '
                    'mods work, and how to get from flint to a province of your own.$(br2)TerraFirmaCraft\'s own '
                    '$(thing)Field Guide$() still explains TFC itself; this book links to it where it helps.',
    'subtitle': 'TerraFormaRoma Field Guide',
    'use_resource_pack': False,
    'dont_generate_book': False,
    'show_progress': False,
    'book_texture': 'patchouli:textures/gui/book_red.png',
    'model': 'patchouli:book_red',
    'creative_tab': 'minecraft:tools_and_utilities',
    'nameplate_color': 'E0B050',
    'header_color': '5A1A10',
    'link_color': '8A2A1A',
    'link_hover_color': 'C0503A',
    'macros': {},
    'version': 1,
}


def load_categories():
    cats = []
    for fn in sorted(os.listdir(CONTENT)):
        if not fn.endswith('.py') or fn.startswith('_'):
            continue
        spec = importlib.util.spec_from_file_location('fg_' + fn[:-3], os.path.join(CONTENT, fn))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        cats.append(mod.CATEGORY)
    keys = [c['key'] for c in cats]
    assert len(keys) == len(set(keys)), 'duplicate category keys'
    return cats


def all_entry_ids(cats):
    return {f"{c['key']}/{e['key']}" for c in cats for e in c['entries']}


def check_links(cats):
    """Fail on links to entries of this book that don't exist."""
    import re
    ids = all_entry_ids(cats)
    bad = []
    for c in cats:
        for e in c['entries']:
            for p in e['pages']:
                for m in re.finditer(r'\$\(l:([^)#]+)(?:#[^)]*)?\)', p.get('text', '')):
                    target = m.group(1)
                    if ':' not in target and target not in ids:
                        bad.append(f"{c['key']}/{e['key']} -> {target}")
    if bad:
        raise SystemExit('broken links:\n  ' + '\n  '.join(bad))


# Patchouli doesn't flow text onto the next page; it cuts it off. Text is measured in book lines (about 26 characters
# each; list items and paragraph breaks start new lines). Longer text continues on extra text pages, split between
# paragraphs, list items or sentences. Checked in game: a full page holds about 15 lines, 13 under a title.
ROOM = {'text': 15, 'text_titled': 13, 'spotlight': 6, 'crafting': 3, 'image': 3}
LINE = 26


def visible_len(s):
    """Book lines the text needs."""
    import math, re
    s = re.sub(r'\$\(br2\)', '\n\n', s)
    s = re.sub(r'\$\(li2?\)', '\n- ', s)
    s = re.sub(r'\$\(br\)', '\n', s)
    s = re.sub(r'\$\([^)]*\)', '', s)
    return sum(max(1, math.ceil(len(line) / LINE)) for line in s.strip('\n').split('\n'))


def split_text(text, first_room, room):
    import re
    chunks, cur, limit = [], '', first_room
    pieces = re.split(r'(\$\(br2\)|(?=\$\(li2?\))|(?<=[.!?:])\s+(?=[A-Z$]))', text)
    for piece in pieces:
        if not piece or piece.isspace():
            continue
        sep = '' if not cur or piece == '$(br2)' or cur.endswith('$(br2)') or piece.startswith('$(li') else ' '
        if cur and visible_len(cur + sep + piece) > limit:
            chunks.append(cur.removesuffix('$(br2)').strip())
            cur, limit = ('' if piece == '$(br2)' else piece), room
        else:
            cur = cur + sep + piece
    if cur.strip():
        chunks.append(cur.removesuffix('$(br2)').strip())
    return [c for c in chunks if c] or ['']


def expand(p):
    """One content page to one or more book pages."""
    kind = 'spotlight' if 'spotlight' in p else 'crafting' if 'crafting' in p else 'image' if 'image' in p else 'text'
    first = ROOM['text_titled'] if kind == 'text' and p.get('title') else ROOM[kind]
    text = p.get('text', '')
    if visible_len(text) <= first:
        return [p]
    parts = split_text(text, first, ROOM['text'])
    return [dict(p, text=parts[0])] + [{'text': t} for t in parts[1:]]


def page_json(p):
    if 'spotlight' in p:
        out = {'type': 'patchouli:spotlight', 'item': p['spotlight']}
    elif 'crafting' in p:
        out = {'type': 'patchouli:crafting', 'recipe': p['crafting']}
        if p.get('crafting2'):
            out['recipe2'] = p['crafting2']
    elif 'image' in p:
        out = {'type': 'patchouli:image', 'images': [p['image']], 'border': True}
    else:
        out = {'type': 'patchouli:text'}
    for k in ('title', 'text', 'anchor'):
        if p.get(k):
            out[k] = p[k]
    return out


def write_book(inst, cats):
    book_dir = os.path.join(inst, 'patchouli_books', BOOK)
    if os.path.exists(book_dir):
        shutil.rmtree(book_dir)
    os.makedirs(book_dir)
    with open(os.path.join(book_dir, 'book.json'), 'w', encoding='utf-8') as f:
        json.dump(BOOK_JSON, f, indent=2, ensure_ascii=False)
    asset_dir = book_dir
    n = 0
    for ci, c in enumerate(cats):
        cdir = os.path.join(asset_dir, 'en_us', 'categories')
        os.makedirs(cdir, exist_ok=True)
        with open(os.path.join(cdir, c['key'] + '.json'), 'w', encoding='utf-8') as f:
            json.dump({'name': c['name'], 'description': c['description'], 'icon': c['icon'], 'sortnum': ci},
                      f, indent=2, ensure_ascii=False)
        edir = os.path.join(asset_dir, 'en_us', 'entries', c['key'])
        os.makedirs(edir, exist_ok=True)
        for ei, e in enumerate(c['entries']):
            entry = {'name': e['name'], 'category': f"{NS}:{c['key']}", 'icon': e['icon'], 'sortnum': ei,
                     'pages': [page_json(q) for p in e['pages'] for q in expand(p)]}
            if e.get('priority'):
                entry['priority'] = True
            with open(os.path.join(edir, e['key'] + '.json'), 'w', encoding='utf-8') as f:
                json.dump(entry, f, indent=2, ensure_ascii=False)
            n += 1
    return n


if __name__ == '__main__':
    inst = sys.argv[1]
    cats = load_categories()
    check_links(cats)
    n = write_book(inst, cats)
    print(f'Liber Coloni: {len(cats)} categories, {n} entries -> {inst}')
