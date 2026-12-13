# TerraFormaRoma, by Travelboy22. Chapter: Agri (group "province"): one quest for every seed, fruit tree, berry
# bush, foraged plant and meat in the pack, each saying where to find it. Built from agri_data.json, which was
# read from the mods' own climate, worldgen and animal spawn data (TFC 4.2.16, Firmalife, Textile, Farmer's
# Delight, Caupona, Beneath). Left out: things a TFC world never offers (FD cabbage and onion, Caupona's
# walnut, wolfberry, fig and silphium, Beneath's ghost pepper, nether wart and roots seeds); those are hidden
# from EMI too (client_scripts/terraforma_hidden.js). Caupona's snail is left out as well: its bait needs walnuts. Predator meats drop thanks to the pack's loot tables.
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, 'agri_data.json'), encoding='utf-8'))
COLUMNS = 12
STEP = 1.25   # grid spacing (compact: quests nearly touch)
SECTIONS = [('crops', 'Crops'), ('trees', 'Fruit Trees'), ('bushes', 'Berry Bushes'),
            ('other_plants', 'Foraging'), ('nether', 'The Nether'), ('meats', 'Meat and Fish'),
            ('made', 'From the Kitchen Knife')]


def _band(t):
    if t < -5:
        return 'polar'
    if t < 5:
        return 'cold'
    if t < 15:
        return 'temperate'
    if t < 23:
        return 'warm'
    return 'tropical'


def climate(t, r):
    """'cold to temperate land (yearly average -9 to 16 °C, 100 to 400 mm of rain)'."""
    t0, t1 = t
    if t0 is None and t1 is None:
        words, nums = 'any climate', ''
    elif t0 is None:
        b = _band(t1)
        words = 'the coldest climates' if b == 'polar' else f'{b} or colder climates'
        nums = f'yearly average up to {t1:g} °C'
    elif t1 is None:
        b = _band(t0)
        words = 'almost any climate' if b == 'polar' else f'{b} or warmer climates'
        nums = f'yearly average from {t0:g} °C'
    else:
        b0, b1 = _band(t0), _band(min(t1, 30))
        words = f'{b0} climates' if b0 == b1 else f'{b0} to {b1} climates'
        nums = f'yearly average {t0:g} to {t1:g} °C'
    r0, r1 = r
    if r0 is not None and r1 is not None:
        rain = f'{r0:g} to {r1:g} mm of rain'
    elif r0 is not None and r0 > 0:
        rain = f'at least {r0:g} mm of rain'
    elif r1 is not None:
        rain = f'at most {r1:g} mm of rain'
    else:
        rain = ''
    inner = ', '.join(x for x in (nums, rain) if x)
    return words + (f' ({inner})' if inner else '')


def forest(f):
    if not f:
        return ''
    lo, hi = f
    if lo >= 2:
        return ', in forests'
    if hi <= 2:
        return ', in open land or light woods'
    return ''


def biome_list(bs):
    names = [b.split(':')[1].replace('_', ' ') for b in bs[:5]]
    return ', '.join(names) + (' and more' if len(bs) > 5 else '')


SEAWEEDS = {'tfc:plant/gutweed', 'tfc:plant/laminaria', 'tfc:plant/milfoil', 'tfc:plant/sago'}
HERB_USE = {'basil': ' Craft it with a knife to make the spice.', 'bay_laurel': ' Craft it with a knife to make the spice.',
            'cilantro': ' Craft it with a knife to make the spice.', 'cardamom': ' Grind it in a quern.',
            'cumin': ' Grind it in a quern.', 'pimento': ' Grind it in a quern, or craft it with a knife, for allspice.',
            'oregano': ' Use it as it is in lasagna.', 'vanilla': ' Dry it to make the spice.'}


def text(e):
    cat, n = e['cat'], e['name']
    where = climate(e['t'], e['r']) + forest(e.get('forest'))
    if cat == 'crops':
        if e.get('note') == 'fd_wild':
            if e['item'] == 'farmersdelight:rice':
                return ['Wild rice (Farmer\'s Delight) grows in wet land: lowlands, salt marshes, tidal flats and karst '
                        'country. Break it for rice and plant it in shallow water on dirt.']
            return [f'Wild {n.lower()} (Farmer\'s Delight) grows in {biome_list(e["biomes"] or [])}. Break it for '
                    'seeds and plant them on farmland.']
        grow = e.get('grow')
        g = f' In a field it grows while the temperature is between {grow[0]:g} and {grow[1]:g} °C.' if grow else ''
        verb = 'grow' if n.endswith('s') else 'grows'
        item = e['item']
        if item.startswith('firmalife:seeds/') and 'grape' in item:
            return [f'Wild {n.lower()} {verb} in {where}. Break the wild vine for seeds. Grow them on a grape trellis: '
                    'two stacked grape trellis posts on each side, strung with jute fiber.'
                    + (f' They grow while the temperature is between {grow[0]:g} and {grow[1]:g} °C.' if grow else '')]
        plant = 'plant them on farmland'
        if item == 'tfc:seeds/rice':
            plant = 'plant them on farmland under one block of fresh water'
        extra = ' Give the plant a stick to climb.' if item in ('tfc:seeds/green_bean', 'tfc:seeds/tomato') else ''
        return [f'Wild {n.lower()} {verb} in {where}. Break the wild crop for seeds and {plant}.{g}{extra}']
    if cat == 'trees':
        return [f'Wild {n.lower()} trees grow in {where}. Bring a sapling home and plant it where the climate suits '
                'it; fruit trees flower and fruit in their own season.']
    if cat == 'bushes':
        return [f'Wild {n.lower()} bushes grow in {where}. Take one home and plant it; bushes fruit in their own '
                'season and spread slowly.']
    if cat == 'other_plants':
        note = e.get('note')
        if note == 'honey':
            return [f'Wild beehives hang in trees in {where}. Take raw honey from a hive (or keep bees yourself).']
        if note == 'kelp':
            return [f'Giant kelp grows in the sea in {where}. Break a kelp flower to take it. Heat it to make dried '
                    'kelp.']
        if e['item'] in SEAWEEDS:
            return [f'{n} grows underwater in {where}. Cut it with shears to take the plant. A knife gives fresh '
                    'seaweed instead.']
        if e['item'].startswith('firmalife:plant/'):
            use = HERB_USE.get(e['item'].split('/')[-1], '')
            return [f'Wild {n.lower()} grows in {where}. Cut it with a knife to take it. You can grow it in a quad '
                    f'planter inside a greenhouse.{use}']
        return [f'{n} grows in shallow fresh water in {where}. Cut it with shears to take the plant. A knife gives '
                'the root instead (not every time).']
    if cat == 'nether':
        where = biome_list(e['biomes']) if e.get('biomes') else 'the Nether'
        return ['Gleamflowers grow wild in the Nether\'s crimson and warped forests. Their seeds come from Nether '
                'fortress and bastion chests. Plant the seeds on soul farmland (tilled soul soil). Like all Nether '
                'crops, they need some block light to grow.' if 'flower' in n.lower() else
                f'{n} grows in the Nether (Beneath): {where}. Pick it there; some are poisonous raw.']
    if cat == 'made':
        return [e['how']]
    # meats
    parts = []
    for a in e.get('animals', []):
        habitat = 'in water' if a.get('habitat') == 'water' else 'on land'
        if 'underground_water_creature' in (a.get('cat') or []):
            habitat = 'in underground water'
        parts.append(f'{a["name"]} ({habitat}, {climate(a["t"], a["r"])})')
    hunt = ' A dangerous hunt: these animals fight back.' if e.get('note') == 'predator' else ''
    return [f'Comes from: {"; ".join(parts)}.{hunt}']


def build():
    quests = [{'key': 'about', 'x': (COLUMNS - 1) / 2.0 * STEP, 'y': -2.0, 'shape': 'octagon', 'size': 1.5,
               'title': 'Agri', 'subtitle': 'Every seed, fruit, herb and meat.',
               'desc': ['One quest for every crop, fruit tree, berry bush, foraged plant and meat in the pack. Each '
                        'one says where to look: the climate (TFC\'s yearly average temperature and rainfall) and, '
                        'for meat, the animal and where it lives.',
                        'Press F3 to see the temperature and rainfall where you stand, or use the world viewer (J). '
                        'Collect them all for the Cornucopia.'],
               'tasks': [{'type': 'checkmark', 'icon': 'tfc:seeds/wheat'}]}]
    y = 0.0
    keys = []
    for cat, label in SECTIONS:
        rows = [e for e in DATA if e['cat'] == cat]
        for i, e in enumerate(rows):
            key = f'{cat[:4]}_{e["item"].split(":")[1].replace("/", "_")}'
            keys.append(key)
            quests.append({'key': key, 'x': (i % COLUMNS) * STEP, 'y': y + (i // COLUMNS) * STEP,
                           'title': e['name'] + (" (Farmer's Delight)" if e['item'].startswith('farmersdelight:') else ''),
                           'subtitle': label, 'desc': text(e),
                           'tasks': [{'item': e['item']}]})
        y += ((len(rows) + COLUMNS - 1) // COLUMNS) * STEP + 0.75
    quests.append({'key': 'cornucopia', 'x': (COLUMNS - 1) / 2.0 * STEP, 'y': y + 0.75, 'deps': keys,
                   'shape': 'gear', 'size': 2.5, 'hide_lines': True,
                   'title': 'Cornucopia', 'subtitle': 'The horn of plenty.',
                   'desc': ['Every crop, fruit, herb and meat of the province has passed through your hands. Take '
                            'the tools of a master farmer: blue steel scythe, hoe, knife and bucket, 300 compost, and '
                            'a stack each of saltpeter, sylvite and guano to keep every field at full strength.'],
                   'tasks': [{'type': 'checkmark', 'icon': 'tfc:metal/scythe/blue_steel'}],
                   'rewards': [{'item': 'tfc:metal/scythe/blue_steel'}, {'item': 'tfc:metal/hoe/blue_steel'},
                               {'item': 'tfc:metal/knife/blue_steel'}, {'item': 'tfc:metal/bucket/blue_steel'},
                               {'item': 'tfc:compost', 'count': 300},
                               {'item': 'tfc:powder/saltpeter', 'count': 64}, {'item': 'tfc:powder/sylvite', 'count': 64},
                               {'item': 'tfc:groundcover/guano', 'count': 64}]})
    return quests


CHAPTER = {
    'key': 'agri', 'order': 42, 'group': 'province', 'icon': 'tfc:seeds/wheat',
    'title': 'Agri', 'subtitle': 'Every seed, fruit, herb and meat, and where to find it.',
    'quests': build(),
}
