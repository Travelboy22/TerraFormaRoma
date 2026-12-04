# TerraFormaRoma quest generator, by Travelboy22.
# Turns the compact chapter outlines in quests/*.py into FTB Quests (2101, file version 13) files:
#   <instance>/config/ftbquests/quests/{data.snbt, chapter_groups.snbt, chapters/*.snbt}
#   <instance>/kubejs/assets/terraforma/lang/en_us/quests_<chapter>.json  (merged into en_us.json)
# Text lives in lang keys ("{tr.q.<chapter>.<quest>.title}"), one block per chapter, like TFG's layout.
# Usage: python -I questgen.py <instance dir>
import hashlib, json, os, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))


def qid(*parts):
    """Stable 16-hex FTB id from a name. First digit 1-7: positive signed long, never 0 ('no id')."""
    h = hashlib.sha1('/'.join(parts).encode()).hexdigest()[:16].upper()
    return str(int(h[0], 16) % 7 + 1) + h[1:]


def snbt(v, ind=0):
    t = '\t'
    if isinstance(v, bool):
        return 'true' if v else 'false'
    if isinstance(v, float):
        return f'{v}d'
    if isinstance(v, int):
        return f'{v}'
    if isinstance(v, Long):
        return f'{v.v}L'
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        if not v:
            return '[ ]'
        if all(isinstance(x, str) for x in v) and len(v) <= 2 and sum(len(x) for x in v) < 60:
            return '[' + ', '.join(snbt(x) for x in v) + ']'
        return '[\n' + '\n'.join(t * (ind + 1) + snbt(x, ind + 1) for x in v) + '\n' + t * ind + ']'
    if isinstance(v, dict):
        if not v:
            return '{ }'
        def key(k):
            return k if all(c.isalnum() or c in '_.-' for c in k) else json.dumps(k)
        return '{\n' + '\n'.join(f'{t * (ind + 1)}{key(k)}: {snbt(v[k], ind + 1)}' for k in sorted(v)) + '\n' + t * ind + '}'
    raise TypeError(type(v))


class Long:
    def __init__(self, v): self.v = v


def item_stack(spec):
    """'tfc:straw' -> plain item; '#tag' -> FTB Filter System smart filter; 'a|b|#c' -> any of them."""
    parts = spec.split('|')
    if len(parts) == 1 and not spec.startswith('#'):
        return {'count': 1, 'id': spec}
    flt = [f'item_tag({p[1:]})' if p.startswith('#') else f'item({p})' for p in parts]
    expr = flt[0] if len(flt) == 1 else 'or(' + ''.join(flt) + ')'
    return {'count': 1, 'id': 'ftbfiltersystem:smart_filter', 'components': {'ftbfiltersystem:filter': expr}}


def build_task(chap, qkey, i, t):
    tid = qid(chap, qkey, 'task', str(i))
    kind = t.get('type', 'item')
    out = {'id': tid, 'type': kind}
    if kind == 'item':
        out['item'] = item_stack(t['item'])
        if t.get('count', 1) > 1:
            out['count'] = Long(t['count'])
    elif kind == 'observation':
        target = t['observe']
        out.update({'observe_type': 1 if target.startswith('#') else 0, 'to_observe': target, 'timer': Long(0)})
        if t.get('icon'):
            out['icon'] = item_stack(t['icon'])
    elif kind == 'advancement':
        out.update({'advancement': t['advancement'], 'criterion': t.get('criterion', '')})
        if t.get('icon'):
            out['icon'] = item_stack(t['icon'])
    elif kind == 'checkmark':
        pass
    if t.get('optional'):
        out['optional_task'] = True
    return out


def load_chapters():
    """Chapter files define CHAPTER; side-quest files define EXTEND = {'chapter': key, 'quests': [...]}."""
    qdir = os.path.join(HERE, 'quests')
    chapters, extensions = [], []
    for f in sorted(os.listdir(qdir)):
        if f.endswith('.py') and not f.startswith('_'):
            spec = importlib.util.spec_from_file_location(f[:-3], os.path.join(qdir, f))
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            if hasattr(m, 'CHAPTER'):
                chapters.append(m.CHAPTER)
            if hasattr(m, 'EXTEND'):
                extensions.append(m.EXTEND)
    by_key = {c['key']: c for c in chapters}
    for ext in extensions:
        by_key[ext['chapter']]['quests'] = by_key[ext['chapter']]['quests'] + ext['quests']
    return sorted(chapters, key=lambda c: c['order'])


GROUPS = [('start', 'Initium'), ('ages', 'The Ages'), ('province', 'The Province'), ('tips', 'Tips')]


def main(inst):
    qroot = os.path.join(inst, 'config', 'ftbquests', 'quests')
    os.makedirs(os.path.join(qroot, 'chapters'), exist_ok=True)
    lang = {'tr.q.file.title': 'TerraFormaRoma'}
    for gkey, gname in GROUPS:
        lang[f'tr.q.group.{gkey}'] = gname

    data = {
        'default_autoclaim_rewards': 'disabled', 'default_consume_items': False, 'default_quest_disable_jei': False,
        'default_quest_shape': 'square', 'default_reward_team': False, 'detection_delay': 20, 'disable_gui': False,
        'drop_book_on_death': False, 'drop_loot_crates': False, 'emergency_items_cooldown': 300, 'grid_scale': 0.5,
        'hide_excluded_quests': False, 'icon': item_stack('terraforma:imperial_charter'), 'lock_message': '',
        'pause_game': True, 'progression_mode': 'linear', 'show_lock_icons': True,
        'title': '{tr.q.file.title}', 'version': 13,
    }
    groups = {'chapter_groups': [{'id': qid('group', g), 'title': '{tr.q.group.%s}' % g} for g, _ in GROUPS]}
    open(os.path.join(qroot, 'data.snbt'), 'w', encoding='utf-8').write(snbt(data) + '\n')
    open(os.path.join(qroot, 'chapter_groups.snbt'), 'w', encoding='utf-8').write(snbt(groups) + '\n')

    all_ids = {}
    chapters = load_chapters()
    for ch in chapters:            # first pass: ids, so dependencies may point across chapters
        for q in ch['quests']:
            all_ids[f"{ch['key']}.{q['key']}"] = qid(ch['key'], q['key'])

    for ch in chapters:
        c = ch['key']
        lp = f'tr.q.{c}'
        lang[f'{lp}.title'] = ch['title']
        if ch.get('subtitle'):
            lang[f'{lp}.subtitle'] = ch['subtitle']
        quests = []
        for q in ch['quests']:
            k = q['key']
            lq = f'{lp}.{k}'
            lang[f'{lq}.title'] = q['title']
            out = {'id': all_ids[f'{c}.{k}'], 'x': float(q['x']), 'y': float(q['y']), 'title': '{%s.title}' % lq,
                   'tasks': [build_task(c, k, i, t) for i, t in enumerate(q['tasks'])]}
            if q.get('subtitle'):
                lang[f'{lq}.subtitle'] = q['subtitle']
                out['subtitle'] = '{%s.subtitle}' % lq
            if q.get('desc'):
                paras = q['desc'] if isinstance(q['desc'], list) else [q['desc']]
                desc = []
                for i, p in enumerate(paras):
                    lang[f'{lq}.desc{i}'] = p
                    if i:
                        desc.append('')
                    desc.append('{%s.desc%d}' % (lq, i))
                out['description'] = desc
            deps = [d if '.' in d else f'{c}.{d}' for d in q.get('deps', [])]
            if deps:
                out['dependencies'] = [all_ids[d] for d in deps]
            if not q.get('icon'):          # observation/checkmark tasks have no item to show: use the task icon
                ic = next((t.get('icon') for t in q['tasks'] if t.get('icon')), None)
                if ic:
                    out['icon'] = item_stack(ic)
            if q.get('icon'):
                out['icon'] = item_stack(q['icon'])
            for opt in ('shape', 'guide_page'):
                if q.get(opt):
                    out[opt] = q[opt]
            if q.get('size'):
                out['size'] = float(q['size'])
            if q.get('optional'):
                out['optional'] = True
            if q.get('any_dep'):
                out['dependency_requirement'] = 'one_completed'
            quests.append(out)
        chap = {'id': qid('chapter', c), 'filename': c, 'group': qid('group', ch['group']), 'icon': item_stack(ch['icon']),
                'order_index': ch['order'], 'title': '{%s.title}' % lp, 'default_quest_shape': '',
                'default_hide_dependency_lines': False, 'quest_links': [], 'quests': quests}
        if ch.get('subtitle'):
            chap['subtitle'] = ['{%s.subtitle}' % lp]
        open(os.path.join(qroot, 'chapters', c + '.snbt'), 'w', encoding='utf-8').write(snbt(chap) + '\n')

    # Merge quest text into the pack's lang file (other keys such as item names are kept).
    lpath = os.path.join(inst, 'kubejs', 'assets', 'terraforma', 'lang', 'en_us.json')
    cur = json.load(open(lpath, encoding='utf-8')) if os.path.exists(lpath) else {}
    cur = {k: v for k, v in cur.items() if not k.startswith('tr.q.')}
    cur.update(lang)
    json.dump(cur, open(lpath, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    n = sum(len(ch['quests']) for ch in chapters)
    print(f'{len(chapters)} chapters, {n} quests, {len(lang)} lang keys -> {qroot}')


if __name__ == '__main__':
    main(sys.argv[1])
