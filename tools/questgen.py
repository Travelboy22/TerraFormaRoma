# TerraFormaRoma quest generator, by Travelboy22.
# Turns the compact chapter outlines in quests/*.py into FTB Quests (2101, file version 13) files:
#   <instance>/config/ftbquests/quests/{data.snbt, chapter_groups.snbt, chapters/*.snbt}
# Quest text is written into the quest files themselves (FTB Quests 2101.1.41+ dropped "{lang.key}" titles).
# Usage: python -I questgen.py <instance dir>
import hashlib, json, os, shutil, sys, importlib.util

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
    """'tfc:straw' -> plain item; '#tag' -> FTB Filter System smart filter; 'a|b|#c' -> any of them;
    'book:<patchouli book id>' -> that Patchouli guide book (mod handbooks are guide books, not items of their own)."""
    if spec.startswith('book:'):
        return {'count': 1, 'id': 'patchouli:guide_book', 'components': {'patchouli:book': spec[5:]}}
    parts = spec.split('|')
    if len(parts) == 1 and not spec.startswith('#'):
        return {'count': 1, 'id': spec}
    flt = [f'item_tag({p[1:]})' if p.startswith('#') else f'item({p})' for p in parts]
    expr = flt[0] if len(flt) == 1 else 'or(' + ''.join(flt) + ')'
    return {'count': 1, 'id': 'ftbfiltersystem:smart_filter', 'components': {'ftbfiltersystem:filter': expr}}


# Tasks that accept a tag or several items show FTB's generic "Smart Filter" item. They get a readable title:
# a hand-written one for tags and mixed lists, otherwise the words all the items' names share ("Any Bronze Ingot").
FILTER_NAMES = {
    '#minecraft:boats': 'Any Boat', '#comforts:sleeping_bags': 'Any Sleeping Bag',
    '#tfcastikorcarts:hand_cart': 'Any Hand Cart', '#tfcastikorcarts:animal_cart': 'Any Animal Cart',
    '#c:bark': 'Any Bark', '#c:foods/bread': 'Any Bread', '#c:foods/fruit': 'Any Fruit', '#c:foods/grain': 'Any Grain',
    '#c:foods/raw_fish': 'Any Raw Fish', '#c:rods/wooden': 'Any Stick', '#c:tools/chisel': 'Any Chisel',
    '#c:tools/hammer|tfc:metal/hammer/copper': 'Any Hammer', '#c:tools/knife': 'Any Knife',
    '#c:tools/saw': 'Any Saw', '#create:packages': 'Any Package', '#create:seats': 'Any Seat',
    '#minecraft:axes': 'Any Axe', '#minecraft:hoes': 'Any Hoe', '#minecraft:shovels': 'Any Shovel',
    '#rnr:base_course': 'Road Base Course', '#tfc:aqueducts': 'Any Aqueduct',
    '#rnr:cobble_road_items|#rnr:flagstone_road_items|#rnr:sett_road_items': 'Any Road Surface',
    '#firmalife:greenhouse/copper|#firmalife:greenhouse/iron|#firmalife:greenhouse/treated_wood': 'Any Greenhouse Block',
    '#tfc:barrels|tfc:wood/barrel/oak': 'Any Barrel', '#tfc:foods/sealed_preserves': 'Any Sealed Preserves',
    '#tfc:rock_knapping': 'Any Loose Rock', '#tfc:support_beams|tfc:wood/support/oak': 'Any Support Beam',
    '#tfc:workbenches|#c:player_workstations/crafting_tables': 'Any Workbench',
    'tfc:ceramic/vessel|#tfc:fired_vessels': 'Any Fired Vessel', 'tfc:metal/lamp/bronze|tfc:metal/lamp/copper|#tfc:lamps': 'Any Lamp',
    'tfc:wood/loom/oak|#tfc:looms': 'Any Loom', 'tfc:wood/sluice/oak|#tfc:sluices': 'Any Sluice',
    'tfc:ore/small_hematite|tfc:ore/normal_hematite|tfc:ore/small_limonite|tfc:ore/normal_limonite|tfc:ore/small_magnetite|tfc:ore/normal_magnetite': 'Any Iron Ore',
    'tfc:ore/small_bismuthinite|tfc:ore/normal_bismuthinite|tfc:ore/small_sphalerite|tfc:ore/normal_sphalerite': 'Bismuthinite or Sphalerite',
    'tfc:powder/saltpeter|tfc:powder/wood_ash|minecraft:bone_meal|tfc:groundcover/guano': 'Any Fertiliser',
    'tfcvolcanoes:mineral/saltpeter|tfcvolcanoes:mineral/salt|tfcvolcanoes:mineral/brimstone|tfcvolcanoes:mineral/apatite': 'Any Volcanic Mineral',
    'firmalife:bucket/red_wine|firmalife:bucket/white_wine|firmalife:bucket/rose_wine|firmalife:bucket/sparkling_wine|firmalife:bucket/dessert_wine|firmalife:olivine_wine_bottle|firmalife:hematitic_wine_bottle|firmalife:volcanic_wine_bottle': 'Any Wine',
    'firmalife:food/gouda|firmalife:food/cheddar|firmalife:food/chevre|firmalife:food/feta|firmalife:food/rajya_metok|firmalife:food/shosha|firmalife:food/blue_cheese|firmalife:food/mozzarella': 'Any Cheese',
    'firmalife:jar/red_grapes|firmalife:jar/white_grapes|firmalife:food/red_grapes|firmalife:food/white_grapes': 'Any Grapes',
    'railways:semaphore|railways:smokestack_long|railways:smokestack_coalburner_brass|railways:black_conductor_cap|railways:black_locometal_boiler': "Any Steam 'n' Rails Part",
    'textile:linen_chestplate|textile:linen_leggings|textile:linen_helmet|textile:cotton_chestplate|textile:cotton_leggings|textile:wool_scarf_item|textile:silk_scarf_item|textile:cotton_scarf_item': 'Any Linen, Cotton or Scarf',
    'textile:flax_fiber|textile:flax': 'Flax',
    'firmalife:clay_oven_bottom|firmalife:brick_oven_bottom|firmalife:insulated_brick_oven_bottom': 'Any Oven Bottom',
    'caupona:felsic_tuff_column_shaft|caupona:calcite_column_shaft|caupona:felsic_tuff_column_fluted_shaft|caupona:calcite_column_fluted_shaft|caupona:felsic_tuff_ionic_column_capital|caupona:calcite_ionic_column_capital': 'Any Column or Capital',
    'tfc:food/grain_soup|tfc:food/fruit_soup|tfc:food/vegetables_soup|tfc:food/protein_soup|tfc:food/dairy_soup': 'Any Soup',
    'caupona:goulash|caupona:fish_soup|caupona:meat_soup|caupona:vegetable_soup|caupona:poultry_soup|caupona:hodgepodge|caupona:borscht|caupona:egg_drop_soup|caupona:mushroom_soup|caupona:pumpkin_soup|caupona:nettle_soup|caupona:porridge|caupona:congee|caupona:gruel|caupona:fish_chowder|caupona:vegetable_chowder': 'Any Stew',
    'tfc:jar/plum|tfc:jar/cherry|tfc:jar/peach|tfc:jar/green_apple|tfc:jar/red_apple|tfc:jar/orange|tfc:jar/blackberry|tfc:jar/strawberry|tfc:jar/raspberry': 'Any Jar of Jam',
    'tfc:blowpipe|tfc:ceramic_blowpipe_with_glass|tfc:blowpipe_with_glass': 'Any Blowpipe',
    'tfc:silica_glass_bottle|tfc:hematitic_glass_bottle|tfc:olivine_glass_bottle|tfc:volcanic_glass_bottle': 'Any Glass Bottle',
    'tfcagedalcohol:bucket/aged_beer|tfcagedalcohol:bucket/aged_cider|tfcagedalcohol:bucket/aged_mead|tfcagedalcohol:bucket/aged_rum|tfcagedalcohol:bucket/aged_sake|tfcagedalcohol:bucket/aged_vodka|tfcagedalcohol:bucket/aged_whiskey|tfcagedalcohol:bucket/aged_rye_whiskey|tfcagedalcohol:bucket/aged_corn_whiskey': 'Any Aged Drink',
    'tfc:bucket/curdled_milk|firmalife:bucket/curdled_goat_milk|firmalife:bucket/curdled_yak_milk': 'Any Curdled Milk',
    'toms_storage:wireless_terminal|toms_storage:adv_wireless_terminal': 'Any Wireless Terminal',
    'via_romana:charting_map|via_romana:charting_compass': 'Charting Map or Compass',
}
NAMES = {}  # item id -> English name, filled from the instance's jars in main()


def load_item_names(inst):
    import glob, zipfile
    names = {}
    paths = sorted(glob.glob(os.path.join(inst, 'mods', '*.jar')))
    client = 'D:/atlauncher/libraries/net/minecraft/client/1.21.1/client-1.21.1.jar'
    for p in paths + ([client] if os.path.isfile(client) else []):
        try:
            z = zipfile.ZipFile(p)
        except zipfile.BadZipFile:
            continue
        for n in z.namelist():
            if n.endswith('/lang/en_us.json'):
                try:
                    names.update(json.loads(z.read(n).decode('utf-8-sig')))
                except ValueError:
                    pass
    return names


def item_name(item):
    ns, _, path = item.partition(':')
    for k in (f'item.{ns}.{path.replace("/", ".")}', f'block.{ns}.{path.replace("/", ".")}'):
        if k in NAMES:
            return NAMES[k]
    return None


def filter_title(spec):
    if spec in FILTER_NAMES:
        return FILTER_NAMES[spec]
    if spec.startswith('#') and '|' not in spec:
        return None
    names = [item_name(p) for p in spec.split('|') if not p.startswith('#')]
    if not names or None in names:
        return None
    words = [n.split() for n in names]
    common = []
    for ws in zip(*[list(reversed(w)) for w in words]):
        if len(set(ws)) != 1:
            break
        common.insert(0, ws[0])
    return 'Any ' + ' '.join(common) if common else None


def check_items(inst, chapters):
    """Stop on quest items or icons that no mod in the instance has (a typo would show as a missing item)."""
    import glob, zipfile
    known = set()
    for p in glob.glob(os.path.join(inst, 'mods', '*.jar')) + ['D:/atlauncher/libraries/net/minecraft/client/1.21.1/client-1.21.1.jar']:
        try:
            z = zipfile.ZipFile(p)
        except (zipfile.BadZipFile, FileNotFoundError):
            continue
        # jar-in-jar mods (e.g. aleki's Nifty Ships inside the Firma: Civilization port) count too
        import io
        zips = [z] + [zipfile.ZipFile(io.BytesIO(z.read(n))) for n in z.namelist()
                      if n.startswith('META-INF/jarjar/') and n.endswith('.jar')]
        for zz in zips:
            for n in zz.namelist():
                m = n.split('/')
                if len(m) > 4 and m[0] == 'assets' and m[2] == 'models' and m[3] == 'item' and n.endswith('.json'):
                    known.add(m[1] + ':' + '/'.join(m[4:])[:-5])
    # item names only: a block name alone (e.g. the Beneath Hellforge multiblock) does not make an item, and a quest
    # icon pointing at one shows as a purple question mark
    known |= {k.split('.', 1)[1].replace('.', ':', 1) for k in NAMES if k.startswith('item.')}
    kjs = os.path.join(inst, 'kubejs', 'assets')
    for p in glob.glob(os.path.join(kjs, '*', 'models', 'item', '**', '*.json'), recursive=True):
        rel = os.path.relpath(p, kjs).replace(os.sep, '/').split('/')
        known.add(rel[0] + ':' + '/'.join(rel[3:])[:-5])
    bad = []
    for ch in chapters:
        specs = [ch.get('icon', '')]
        for q in ch['quests']:
            specs.append(q.get('icon', ''))
            specs += [t.get('item', '') for t in q['tasks']] + [t.get('icon', '') for t in q['tasks']]
            for r in q.get('rewards', []):    # reward items and every item a choice reward offers
                specs += [r.get('item', '')] + list(r.get('choice', []))
            for spec in specs:
                for part in (spec or '').split('|'):
                    if part and not part.startswith(('#', 'book:')) and part not in known:
                        bad.append(f"{ch['key']}.{q['key']}: {part}")
            specs = []
    if bad:
        raise SystemExit('unknown items:\n  ' + '\n  '.join(sorted(set(bad))))


def build_task(chap, qkey, i, t):
    tid = qid(chap, qkey, 'task', str(i))
    kind = t.get('type', 'item')
    out = {'id': tid, 'type': kind}
    if kind == 'item':
        out['item'] = item_stack(t['item'])
        if '#' in t['item'] or '|' in t['item']:
            title = t.get('title') or filter_title(t['item'])
            if not title:
                raise SystemExit(f'{chap}.{qkey}: give the task a title, or add {t["item"]!r} to FILTER_NAMES')
            out['title'] = title
        if t.get('count', 1) > 1:
            out['count'] = Long(t['count'])
        if t['item'].startswith('book:'):
            out['match_components'] = 'fuzzy'   # any copy of that book counts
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
    elif kind == 'fluid':              # a fluid in any container (TFC buckets keep their own item id when filled)
        out.update({'fluid': t['fluid'], 'amount': Long(t.get('amount', 1000))})
    elif kind == 'dimension':          # enter a dimension, e.g. minecraft:the_nether
        out['dimension'] = t['dimension']
    elif kind == 'kill':               # kill an entity type
        out.update({'entity': t['entity'], 'value': Long(t.get('count', 1))})
    if t.get('icon') and kind in ('dimension', 'kill', 'fluid'):
        out['icon'] = item_stack(t['icon'])
    if t.get('optional'):
        out['optional_task'] = True
    return out


sys.path.insert(0, HERE)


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
    import quest_layout                 # chapters with 'layout' get their x/y computed (see quest_layout.py)
    for c in chapters:
        if c.get('layout'):
            crossings = quest_layout.apply(c)
            if crossings:
                print(f"  layout {c['key']}: {crossings} line crossing(s) left")
    return sorted(chapters, key=lambda c: c['order'])


# FTB Quests' own "open in guide" button doesn't reach Patchouli on 1.21.1 (it sends an unhandled click event), so
# guide_page becomes a clickable line in the description: FTB opens 'docs:patchouli,<book>,<entry>' links in Patchouli.
GUIDE_LABELS = {'tfc:field_guide': "Read more in TFC's Field Guide", 'patchouli:liber_coloni': 'Read more in Liber Coloni'}

GROUPS = [('start', 'Initium'), ('ages', 'The Ages'), ('province', 'The Province'), ('opera', 'Opera'),
          ('tips', 'Tips')]


def apply_rewards(chapters):
    """Rewards live in tools/quest_rewards.py (REWARDS = {'chapter.quest': [reward, ...]}), apart from the quest text, so
    they can be reviewed and balanced in one place. A quest's own 'rewards' in its chapter file wins."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quest_rewards.py')
    if not os.path.exists(path):
        return
    ns = {}
    exec(open(path, encoding='utf-8').read(), ns)
    table = ns.get('REWARDS', {})
    keys = {f"{ch['key']}.{q['key']}": q for ch in chapters for q in ch['quests']}
    unknown = sorted(k for k in table if k not in keys)
    if unknown:
        raise SystemExit('quest_rewards.py names quests that do not exist:\n  ' + '\n  '.join(unknown))
    for k, rewards in table.items():
        if not keys[k].get('rewards'):
            keys[k]['rewards'] = rewards


def main(inst):
    NAMES.update(load_item_names(inst))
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
        'pause_game': True, 'progression_mode': 'flexible', 'show_lock_icons': True,
        'title': lang['tr.q.file.title'], 'version': 13,
    }
    groups = {'chapter_groups': [{'id': qid('group', g), 'title': lang['tr.q.group.%s' % g]} for g, _ in GROUPS]}
    open(os.path.join(qroot, 'data.snbt'), 'w', encoding='utf-8').write(snbt(data) + '\n')
    open(os.path.join(qroot, 'chapter_groups.snbt'), 'w', encoding='utf-8').write(snbt(groups) + '\n')

    all_ids = {}
    chapters = load_chapters()
    apply_rewards(chapters)
    check_items(inst, chapters)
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
            out = {'id': all_ids[f'{c}.{k}'], 'x': float(q['x']), 'y': float(q['y']), 'title': q['title'],
                   'tasks': [build_task(c, k, i, t) for i, t in enumerate(q['tasks'])]}
            if q.get('subtitle'):
                lang[f'{lq}.subtitle'] = q['subtitle']
                out['subtitle'] = q['subtitle']
            if q.get('desc'):
                paras = q['desc'] if isinstance(q['desc'], list) else [q['desc']]
                desc = []
                for i, p in enumerate(paras):
                    lang[f'{lq}.desc{i}'] = p
                    if i:
                        desc.append('')
                    desc.append(p)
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
            guides = q.get('guide_page')
            if guides:
                desc = out.setdefault('description', [])
                for g in (guides if isinstance(guides, list) else [guides]):
                    book, _, page = g.partition(' ')
                    label = GUIDE_LABELS.get(book, 'Read more in the guide')
                    desc += ['', json.dumps({'text': '\u25b6 ' + label, 'color': 'gold', 'underlined': True,
                                             'clickEvent': {'action': 'open_url',
                                                            'value': f'docs:patchouli,{book},{page}'}})]
            for opt in ('shape',):
                if q.get(opt):
                    out[opt] = q[opt]
            if q.get('size'):
                out['size'] = float(q['size'])
            if q.get('optional'):
                out['optional'] = True
            if q.get('any_dep'):
                out['dependency_requirement'] = 'one_completed'
            if q.get('hide_lines'):          # many dependencies: don't draw a line from each
                out['hide_dependency_lines'] = True
            if q.get('rewards'):             # [{'item': id, 'count': n}]: item rewards
                out['rewards'] = []          # [{'choice': [id, ...], 'count': n}]: the player picks one of them
                for i, r in enumerate(q['rewards']):
                    if r.get('choice'):      # FTB choice reward with its table embedded (table_id -1 + table_data)
                        n = int(r.get('count', 1))
                        entries = []
                        for j, it in enumerate(r['choice']):
                            e = {'id': qid(c, k, 'reward', str(i), 'choice', str(j)), 'type': 'item', 'item': item_stack(it)}
                            if n > 1:
                                e['count'] = n
                            entries.append(e)
                        out['rewards'].append({'id': qid(c, k, 'reward', str(i)), 'type': 'choice', 'table_id': Long(-1),
                                               'table_data': {'loot_size': 1, 'rewards': entries}})
                        continue
                    st = item_stack(r['item'])
                    n = int(r.get('count', 1))
                    rw = {'id': qid(c, k, 'reward', str(i)), 'type': 'item', 'item': st}
                    if n > 1:
                        rw['count'] = n      # FTB's reward count: more than a stack is given as several stacks
                    out['rewards'].append(rw)
            quests.append(out)
        chap = {'id': qid('chapter', c), 'filename': c, 'group': qid('group', ch['group']), 'icon': item_stack(ch['icon']),
                'order_index': ch['order'], 'title': ch['title'], 'default_quest_shape': '',
                'default_hide_dependency_lines': False, 'quest_links': [], 'quests': quests}
        if ch.get('subtitle'):
            chap['subtitle'] = [ch['subtitle']]
        open(os.path.join(qroot, 'chapters', c + '.snbt'), 'w', encoding='utf-8').write(snbt(chap) + '\n')

    # Strip old quest text from the pack's lang file (other keys such as item names are kept).
    lpath = os.path.join(inst, 'kubejs', 'assets', 'terraforma', 'lang', 'en_us.json')
    cur = json.load(open(lpath, encoding='utf-8')) if os.path.exists(lpath) else {}
    cur = {k: v for k, v in cur.items() if not k.startswith('tr.q.')}
    json.dump(cur, open(lpath, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    # FTB Quests 2101.1.41+ no longer resolves "{lang.key}" titles, so the text is written into the quest files
    # themselves. FTB may move it to its own lang/<locale>.snbt when it saves; drop any stale copy here.
    shutil.rmtree(os.path.join(qroot, 'lang'), ignore_errors=True)
    n = sum(len(ch['quests']) for ch in chapters)
    print(f'{len(chapters)} chapters, {n} quests, {len(lang)} lang keys -> {qroot}')


if __name__ == '__main__':
    main(sys.argv[1])
