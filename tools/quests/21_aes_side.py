# TerraFormaRoma, by Travelboy22. Side quests for Aes (Bronze Age). Optional, heart-shaped.
FG = 'tfc:field_guide tfc:'

EXTEND = {'chapter': 'aes', 'quests': [
    {'key': 'side_bark', 'x': 0, 'y': 9, 'deps': ['start'], 'shape': 'heart', 'optional': True,
     'title': 'Bark', 'subtitle': 'Nothing goes to waste.',
     'desc': ['Right-click a log with an axe to strip its bark (TFC Debark). Ground bark goes on the compost heap '
              'or into the fire. Tannin still comes from logs.'],
     'tasks': [{'item': '#c:bark', 'count': 8}]},
    {'key': 'side_loom', 'x': 2, 'y': 9, 'deps': ['start'], 'shape': 'heart', 'optional': True,
     'title': 'The Loom', 'desc': ['Jute fiber on a loom makes burlap: sacks, sails, simple clothes.'],
     'tasks': [{'item': 'tfc:wood/loom/oak|#tfc:looms'}, {'item': 'tfc:burlap_cloth', 'count': 4}]},
    {'key': 'side_rope', 'x': 4, 'y': 9, 'deps': ['side_loom'], 'shape': 'heart', 'optional': True,
     'title': 'Oil Nets', 'desc': ['Boil olive or canola paste with water in a pot. Put a jute net into a barrel of that oily water to '
                                        'get oil. Rinse the dirty net in a barrel of water to use it again.'],
     'tasks': [{'item': 'tfc:jute_net'}]},
    {'key': 'side_lamp', 'x': 6, 'y': 9, 'deps': ['bronze_anvil'], 'shape': 'heart', 'optional': True,
     'title': 'Lucerna', 'subtitle': 'A lamp that does not burn out.',
     'desc': ['Forge an unfinished lamp and add lamp glass, blown with a blowpipe. Filled with tallow or olive oil, '
              'it burns for a long time. Romans lit their houses with oil lamps.'],
     'tasks': [{'item': 'tfc:metal/lamp/bronze|tfc:metal/lamp/copper|#tfc:lamps'}]},
    {'key': 'side_armour', 'x': 8, 'y': 9, 'deps': ['bronze_anvil'], 'shape': 'heart', 'optional': True,
     'title': 'Bronze Armour', 'desc': ['A bronze helmet and shield: the legionary starts here.'],
     'tasks': [{'item': 'tfc:metal/helmet/bronze'}, {'item': 'tfc:metal/shield/bronze'}]},
    {'key': 'side_sluice', 'x': 10, 'y': 9, 'deps': ['propick'], 'shape': 'heart', 'optional': True,
     'title': 'Panning and Sluices', 'guide_page': FG + 'getting_started/panning',
     'desc': ['Gravel from rivers hides small ore. A sluice washes it for you.'],
     'tasks': [{'item': 'tfc:wood/sluice/oak|#tfc:sluices'}]},
    # TFC Hammer Time (Gourmandd's port), added 2026-12-10
    {'key': 'side_hammer_time', 'x': 12, 'y': 9, 'deps': ['lapidea.copper_anvil'], 'shape': 'heart', 'optional': True,
     'title': 'Sledge and Spade', 'subtitle': 'Three by three.',
     'desc': ['A sledgehammer breaks stone and an excavator digs earth three blocks by three at a time. Forge a '
              'sledgehammer head from a double ingot or an excavator head from a sheet, or cast either in a fired '
              'mold. Put the head, a rod of the same metal and a stick in a column, top to bottom.'],
     'tasks': [{'item': '|'.join(f'tfc_hammer_time:metal/{t}/{m}' for t in ('sledgehammer', 'excavator')
                                 for m in ('copper', 'bismuth_bronze', 'black_bronze', 'bronze', 'wrought_iron',
                                           'steel', 'black_steel', 'blue_steel', 'red_steel')),
                'title': 'Any sledgehammer or excavator'}],
     'rewards': [{'item': 'minecraft:charcoal', 'count': 16}]},
]}
