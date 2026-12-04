# TerraFormaRoma quest checker, by Travelboy22.
# Checks every item id and item tag used in tools/quests/*.py against the instance's mod jars
# (item models and tag files) and the KubeJS-registered items/tags. Offline, no game needed.
# Usage: python -I questcheck.py <instance dir>
import os, re, sys, zipfile, importlib.util, json

HERE = os.path.dirname(os.path.abspath(__file__))
inst = sys.argv[1]
items, tags = set(), set()
for j in os.listdir(os.path.join(inst, 'mods')):
    if not j.endswith('.jar'):
        continue
    try:
        z = zipfile.ZipFile(os.path.join(inst, 'mods', j))
    except Exception:
        continue
    for n in z.namelist():
        m = re.match(r'assets/([a-z0-9_.-]+)/models/item/(.+)\.json$', n)
        if m:
            items.add(f'{m[1]}:{m[2]}')
        m = re.match(r'data/([a-z0-9_.-]+)/tags/items?/(.+)\.json$', n)
        if m:
            tags.add(f'{m[1]}:{m[2]}')
# vanilla items aren't in jars: accept minecraft:* ids, and add the pack's own
items.add('terraforma:imperial_charter')
src = ''.join(open(os.path.join(d, f), encoding='utf-8').read()
              for d, _, fs in os.walk(os.path.join(inst, 'kubejs', 'server_scripts')) for f in fs if f.endswith('.js'))
tags.update(re.findall(r"event\.add\('([a-z0-9_]+:[a-z0-9_/]+)'", src))

bad = []
for f in sorted(os.listdir(os.path.join(HERE, 'quests'))):
    if not f.endswith('.py'):
        continue
    spec = importlib.util.spec_from_file_location(f[:-3], os.path.join(HERE, 'quests', f))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    ch = getattr(m, 'CHAPTER', None) or {'key': m.EXTEND['chapter'] + '(side)', 'quests': m.EXTEND['quests']}
    specs = [('chapter icon', ch['icon'])] if ch.get('icon') else []
    for q in ch['quests']:
        for t in q['tasks']:
            if t.get('item'):
                specs.append((q['key'], t['item']))
            if t.get('icon'):
                specs.append((q['key'] + ' icon', t['icon']))
        if q.get('icon'):
            specs.append((q['key'] + ' icon', q['icon']))
    for where, s in specs:
        parts = s.split('|')
        ok = []
        for p in parts:
            if p.startswith('#'):
                ok.append(p[1:] in tags)
            else:
                ok.append(p in items or p.startswith('minecraft:'))
        missing = [p for p, o in zip(parts, ok) if not o]
        if not any(ok):
            bad.append(f'ERROR {ch["key"]}.{where}: none of {parts} exists')
        elif missing:
            bad.append(f'note  {ch["key"]}.{where}: unknown alternatives {missing}')
print('\n'.join(bad) if bad else 'all quest items and tags exist')
