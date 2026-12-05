# TerraFormaRoma, by Travelboy22. Chapter: Create: Aquaeductus (group "opera"): Roman water lifting.
# The mod's lifters and noria feed TFC's own stone aqueducts; a running lifter is the source of an aqueduct line,
# whose far end spills flowing water.
GUIDE = 'patchouli:liber_coloni patchouli:aquaeductus/'

CHAPTER = {
    'key': 'aquaeductus', 'order': 82, 'group': 'opera', 'icon': 'createaquaeductus:noria',
    'title': 'Create: Aquaeductus', 'subtitle': 'Lift the river, and let the aqueduct carry it.',
    'quests': [
        {'key': 'book', 'x': 0, 'y': 0, 'deps': ['aes.start'], 'shape': 'octagon',
         'title': 'De Aquaeductu', 'subtitle': 'Frontinus wrote the book on it.',
         'desc': ['Create: Aquaeductus lifts water out of rivers: the noria, the Archimedes screw, the chain pump and '
                  'the bucket chain. They pour into TFC\'s own stone aqueducts, which carry the water on. A noria needs '
                  'no power at all; a water wheel or a horse can turn the others.',
                  'Its guide, De Aquaeductu, is a book plus any machine or cistern from the mod.'],
         'guide_page': GUIDE + 'overview',
         'tasks': [{'item': 'book:createaquaeductus:de_aquaeductu'}]},
        {'key': 'aqueducts', 'x': 2, 'y': 0, 'deps': ['book'],
         'title': 'Aqueducts', 'guide_page': 'tfc:field_guide tfc:food/aqueducts',
         'desc': ['TFC\'s stone aqueducts carry water along their whole length from a source at one open end and pour '
                  'it out of the other. A working lifter or noria is that source: start the line just below where the '
                  'machine pours, and lead it to your fields.',
                  'While the machine runs the line stays full and its far end spills water into a pond, a ditch or a '
                  'barrel. Water beside the line keeps farmland moist.'],
         'tasks': [{'item': '#tfc:aqueducts', 'count': 8}]},
        {'key': 'noria', 'x': 4, 'y': -1.5, 'deps': ['aqueducts'],
         'title': 'The Noria', 'subtitle': 'The river lifts itself.',
         'desc': ['A wheel of pots turned by the current. Put its hub three blocks above moving water; still water '
                  'won\'t turn it. It lifts water five blocks and pours into an aqueduct or tank beside the wheel, one '
                  'block below its top.'],
         'tasks': [{'item': 'createaquaeductus:noria'}]},
        {'key': 'screw', 'x': 4, 'y': 0, 'deps': ['aqueducts', 'aes.bronze_anvil'],
         'title': 'The Archimedes Screw',
         'desc': ['Place the head facing where the water should go: it pours down a chute into the block in front and '
                  'one down, where the aqueduct starts. Click the head with screw sections until they reach the river; '
                  'it lifts one block up for each block back, up to six. Turn it with a shaft into a side of the head.',
                  'Its bottom must sit in a river or pond with water around it. It never takes water from a tank.'],
         'tasks': [{'item': 'createaquaeductus:archimedes_screw'},
                   {'item': 'createaquaeductus:archimedes_screw_segment', 'count': 4}]},
        {'key': 'watered', 'x': 6, 'y': 0, 'deps': ['screw'],
         'title': 'Water on the Hill',
         'desc': ['Lift river water into an aqueduct and lead it to a field above the river. Tick this when water '
                  'spills from the far end.'],
         'tasks': [{'type': 'checkmark', 'icon': 'tfc:wooden_bucket'}]},
        {'key': 'cistern', 'x': 4, 'y': 1.5, 'deps': ['aqueducts'], 'optional': True, 'shape': 'heart',
         'title': 'The Cistern',
         'desc': ['A cistern holds eight buckets. Lifters pour into it, and a bucket chain built down into it lifts '
                  'the water on. A comparator reads how full it is.'],
         'tasks': [{'item': 'createaquaeductus:cistern'}]},
        {'key': 'chain_pump', 'x': 6, 'y': -1.5, 'deps': ['screw'], 'optional': True, 'shape': 'heart',
         'title': 'The Chain Pump',
         'desc': ['Wooden paddles between two chains climb a long trough: one block up for every two back, up to '
                  'eight. Build it like the screw, with trough sections.'],
         'tasks': [{'item': 'createaquaeductus:chain_pump'}]},
        {'key': 'bucket_chain', 'x': 8, 'y': 0, 'deps': ['watered', 'ferrum.wrought_iron'],
         'title': 'The Bucket Chain',
         'desc': ['A wrought iron chain of buckets lifts water straight up, up to sixteen blocks: higher than any '
                  'screw, and the slowest. The machine that drained Roman mines.'],
         'tasks': [{'item': 'createaquaeductus:bucket_chain'}]},
        {'key': 'well', 'x': 10, 'y': 0, 'deps': ['bucket_chain'], 'shape': 'gear',
         'title': 'Lifting in Stages',
         'desc': ['Lead an aqueduct line into an Aqueduct Well and build a bucket chain down into it: it scoops up '
                  'the line\'s water and lifts it into a higher aqueduct. Each stage needs its own power.'],
         'tasks': [{'item': 'createaquaeductus:aqueduct_well'}]},
    ],
}
