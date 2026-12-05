# TerraFormaRoma, by Travelboy22. Aes quests for Create: Aquaeductus (Roman water lifting).
# Since the mod's 2026-12-05 build its lifters and noria feed TFC's own stone aqueducts (its channel, arch and outlet
# blocks are gone). A running lifter is the source of an aqueduct line; the far end spills flowing water.
EXTEND = {'chapter': 'aes', 'quests': [
    {'key': 'aq_book', 'x': 0, 'y': 11, 'deps': ['start'], 'shape': 'octagon',
     'title': 'De Aquaeductu', 'subtitle': 'Frontinus wrote the book on it.',
     'desc': ['Create: Aquaeductus lifts water out of rivers: the noria, the Archimedes screw, the chain pump and '
              'the bucket chain. They pour into TFC\'s own stone aqueducts, which carry the water on. A noria needs '
              'no power at all; a water wheel or a horse can turn the others.',
              'Its guide, De Aquaeductu, is a book plus any machine or cistern from the mod.'],
     'guide_page': 'patchouli:liber_coloni patchouli:aquaeductus/overview',
     'tasks': [{'type': 'checkmark'}]},
    {'key': 'aq_channel', 'x': 2, 'y': 11, 'deps': ['aq_book'],
     'title': 'Aqueducts', 'guide_page': 'tfc:field_guide tfc:food/aqueducts',
     'desc': ['TFC\'s stone aqueducts carry water along their whole length from a source at one open end and pour '
              'it out of the other. A working lifter or noria is that source: start the line just below where the '
              'machine pours, and lead it to your fields.',
              'While the machine runs the line stays full and its far end spills water into a pond, a ditch or a '
              'barrel. Water beside the line keeps farmland moist.'],
     'tasks': [{'item': '#tfc:aqueducts', 'count': 8}]},
    {'key': 'aq_noria', 'x': 4, 'y': 10, 'deps': ['aq_channel'],
     'title': 'The Noria', 'subtitle': 'The river lifts itself.',
     'desc': ['A noria is a wheel of pots turned by the current. Put its hub three blocks above moving water; '
              'still water won\'t turn it. It lifts water five blocks and pours into an aqueduct or tank beside '
              'the wheel, one block below its top.'],
     'tasks': [{'item': 'createaquaeductus:noria'}]},
    {'key': 'aq_cistern', 'x': 4, 'y': 12, 'deps': ['aq_channel'], 'optional': True, 'shape': 'heart',
     'title': 'The Cistern',
     'desc': ['A cistern holds eight buckets. Lifters pour into it, and a bucket chain built down into it lifts '
              'the water on, so water can climb in stages. A comparator reads how full it is.'],
     'tasks': [{'item': 'createaquaeductus:cistern'}]},
    {'key': 'aq_screw', 'x': 6, 'y': 11, 'deps': ['aq_channel', 'bronze_anvil'],
     'title': 'The Archimedes Screw',
     'desc': ['Place the head facing where the water should go: it pours down a chute into the block in front and '
              'one down, where the aqueduct starts. Click the head with screw sections until they reach the river; '
              'it lifts one block up for each block back, up to six. Turn it with a shaft into a side of the head.',
              'Its bottom must sit in a river or pond with water around it. It never takes water from a tank.'],
     'tasks': [{'item': 'createaquaeductus:archimedes_screw'},
               {'item': 'createaquaeductus:archimedes_screw_segment', 'count': 4}]},
    {'key': 'aq_chain_pump', 'x': 8, 'y': 11, 'deps': ['aq_screw'], 'optional': True, 'shape': 'heart',
     'title': 'The Chain Pump',
     'desc': ['Wooden paddles between two chains climb a long trough: one block up for every two back, up to '
              'eight. Build it like the screw, with trough sections.'],
     'tasks': [{'item': 'createaquaeductus:chain_pump'}]},
]}
