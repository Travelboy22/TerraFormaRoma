# TerraFormaRoma, by Travelboy22. Side quests for Aes (Bronze Age). Optional, heart-shaped.
FG = 'tfc:field_guide tfc:'

EXTEND = {'chapter': 'aes', 'quests': [
    {'key': 'side_bark', 'x': 0, 'y': 9, 'deps': ['start'], 'shape': 'heart', 'optional': True,
     'title': 'Bark', 'subtitle': 'Nothing goes to waste.',
     'desc': ['Right-click a log with an axe to strip its bark (TFC Debark). Ground bark goes into the tannin '
              'barrel for leather, or onto the compost heap.'],
     'tasks': [{'item': '#c:bark', 'count': 8}]},
    {'key': 'side_loom', 'x': 2, 'y': 9, 'deps': ['start'], 'shape': 'heart', 'optional': True,
     'title': 'The Loom', 'desc': ['Jute fibre on a loom makes burlap: sacks, sails, simple clothes.'],
     'tasks': [{'item': 'tfc:wood/loom/oak|#tfc:looms'}, {'item': 'tfc:burlap_cloth', 'count': 4}]},
    {'key': 'side_rope', 'x': 4, 'y': 9, 'deps': ['side_loom'], 'shape': 'heart', 'optional': True,
     'title': 'Rope and Nets', 'desc': ['A jute net catches fish in shallow water.'],
     'tasks': [{'item': 'tfc:jute_net'}]},
    {'key': 'side_lamp', 'x': 6, 'y': 9, 'deps': ['bronze_anvil'], 'shape': 'heart', 'optional': True,
     'title': 'Lucerna', 'subtitle': 'A lamp that does not burn out.',
     'desc': ['A metal lamp filled with tallow or olive oil burns for a long time. Romans lit their houses '
              'with oil lamps.'],
     'tasks': [{'item': 'tfc:metal/lamp/bronze|tfc:metal/lamp/copper|#tfc:lamps'}]},
    {'key': 'side_armour', 'x': 8, 'y': 9, 'deps': ['bronze_anvil'], 'shape': 'heart', 'optional': True,
     'title': 'Bronze Armour', 'desc': ['A bronze helmet and shield: the legionary starts here.'],
     'tasks': [{'item': 'tfc:metal/helmet/bronze'}, {'item': 'tfc:metal/shield/bronze'}]},
    {'key': 'side_sluice', 'x': 10, 'y': 9, 'deps': ['propick'], 'shape': 'heart', 'optional': True,
     'title': 'Panning and Sluices', 'guide_page': FG + 'getting_started/panning',
     'desc': ['Gravel from rivers hides small ore. A sluice washes it for you.'],
     'tasks': [{'item': 'tfc:wood/sluice/oak|#tfc:sluices'}]},
]}
