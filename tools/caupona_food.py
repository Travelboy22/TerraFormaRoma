# TerraFormaRoma, by Travelboy22.
# Gives Caupona's dishes TFC food data (decay + nutrition), so Roman cooking follows TFC's food rules.
# Values are by dish family: soups rot fast, aspics (jellied) keep long, loaves add grain.
# Usage: python -I caupona_food.py <instance dir>
import json, os, re, sys, zipfile

inst = sys.argv[1]
jar = next(os.path.join(inst, 'mods', f) for f in os.listdir(os.path.join(inst, 'mods')) if f.startswith('Caupona-'))
names = sorted({m[1] for n in zipfile.ZipFile(jar).namelist()
                if (m := re.match(r'assets/caupona/models/item/([a-z_]+)\.json$', n))})

NOT_FOOD = re.compile(r'(column|counter|chimney|caliduct|firebox|hypocaust|stove|brick|slab|stairs|wall|tesserae|lateres|'
                      r'statue|fence|tile|pan$|pot$|ladle|skimmer|situla|lead|opus|mud_|stone_|vivid|litharge|bait|'
                      r'spice_jar|dolium|_block|sapling|leaves|log$|planks|bush|fumarole|pumice|book|door|window|basin|'
                      r'well|bath|hot_spring|sign|_based|clay_cistern|heat_haze|felsic|gravy_boat|kitchen_rail|'
                      r'loaf_bowl|loaf_heap|loaf_dough|mosaic|oil_bottle|brazier|soot|stripped|wood|workbench|walnut_|'
                      r'^water|mucus|gelatin|asafoetida|silphium|chronoconis|asses|scraps|tessellation|^milk$|^stock$|'
                      r'_fruits$|^snail$)')
NUTRIENT = [
    (r'meat|beef|poultry|fish|seafood|fillet|snail|goulash|ukha|egg|fricassee|huevos|bisque|chowder', 'protein'),
    (r'vegetable|greens|roots|mushroom|nettle|borscht|pumpkin|seaweed|okroshka|acquacotta|hodgepodge|nail_soup', 'vegetables'),
    (r'loaf|porridge|congee|gruel|rice|crumb', 'grain'),
    (r'milk|custard|cream|stracciatella', 'dairy'),
    (r'fig|wolfberr|walnut|goji', 'fruit'),
]

out_dir = os.path.join(inst, 'kubejs', 'data', 'terraforma', 'tfc', 'food')
os.makedirs(out_dir, exist_ok=True)
for f in os.listdir(out_dir):
    if f.startswith('caupona_'):
        os.remove(os.path.join(out_dir, f))
made = []
for n in names:
    if NOT_FOOD.search(n):
        continue
    data = {'ingredient': {'item': f'caupona:{n}'}, 'hunger': 4, 'saturation': 2.0, 'decay_modifier': 2.5}
    if n.endswith('_aspic'):
        data['decay_modifier'] = 0.5          # jellied: the Roman way to keep food
    elif n.endswith('_loaf'):
        data.update(decay_modifier=1.5, hunger=6)
    elif re.search(r'soup|stew|chowder|stock|goulash|borscht|ukha|okroshka|bisque|congee|gruel|porridge|tongsui', n):
        data['decay_modifier'] = 3.0
    if n in ('fig', 'walnut', 'wolfberries'):
        data.update(hunger=2, saturation=0.5, decay_modifier=1.0)
    for pat, key in NUTRIENT:
        if re.search(pat, n):
            data[key] = data.get(key, 0) + 1.5
    if n.endswith('_loaf'):
        data['grain'] = data.get('grain', 0) + 1.0
    json.dump(data, open(os.path.join(out_dir, f'caupona_{n}.json'), 'w'), indent=1)
    made.append(n)
print(len(made), 'Caupona foods:', ' '.join(made))
