# TerraFormaRoma: turn TFC/Firmalife/AFC quern recipes into Create recipes.
# Non-food: milling + crushing with a bonus chance. Food (grain -> flour, olives -> paste):
# milling only, 1:1, still refusing rotten input. Create can't copy food data, so milled
# flour starts fresh (the hand quern keeps the grain's age).
import json, sys, zipfile, os
mods, out = sys.argv[1], sys.argv[2]
jars = [j for j in os.listdir(mods) if j.startswith(('TerraFirmaCraft-', 'Firmalife-', 'afc-'))]
n = skipped = food = 0
for jar in jars:
    z = zipfile.ZipFile(os.path.join(mods, jar))
    for name in z.namelist():
        if '/recipe/quern/' not in name or not name.endswith('.json'): continue
        r = json.loads(z.read(name))
        ing, res = r.get('ingredient'), r.get('result', {})
        rid = name.split('/recipe/quern/')[1][:-5].replace('/', '_')
        ns = name.split('/')[1]
        if ing and isinstance(ing, dict) and ing.get('type') == 'tfc:and' and \
                {'type': 'tfc:not_rotten'} in ing.get('children', []):
            stack = res.get('stack', res)
            if 'id' not in stack or [m for m in res.get('modifiers', []) if m.get('type') != 'tfc:copy_food']:
                skipped += 1; continue
            rec = {'type': 'create:milling', 'ingredients': [ing], 'processing_time': 150,
                   'results': [{'id': stack['id'], 'count': stack.get('count', 1)}]}
            d = os.path.join(out, 'milling'); os.makedirs(d, exist_ok=True)
            json.dump(rec, open(os.path.join(d, f'{ns}_{rid}.json'), 'w'), indent=1)
            food += 1; continue
        if not ing or 'modifiers' in res or 'stack' in res or (isinstance(ing, dict) and ing.get('type')):
            skipped += 1; continue   # anything else unusual stays on the hand quern
        count = res.get('count', 1)
        main = {'id': res['id'], 'count': count}
        ings = ing if isinstance(ing, list) else [ing]
        for kind, chance in (('milling', 0.25), ('crushing', 0.5)):
            rec = {'type': f'create:{kind}', 'ingredients': [ings if len(ings) > 1 else ings[0]],
                   'processing_time': 200 if kind == 'milling' else 150,
                   'results': [main, {'id': res['id'], 'count': max(1, count // 3), 'chance': chance}]}
            d = os.path.join(out, kind); os.makedirs(d, exist_ok=True)
            json.dump(rec, open(os.path.join(d, f'{ns}_{rid}.json'), 'w'), indent=1)
        n += 1
print('converted', n, 'food (milling only)', food, 'skipped', skipped)
