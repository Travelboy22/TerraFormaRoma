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
    # Firma Nets (Travelboy22), added 2026-12-10
    {'key': 'side_set_net', 'x': 6, 'y': 11, 'deps': ['side_rope'], 'shape': 'heart', 'optional': True,
     'title': 'Nets for Fish', 'subtitle': 'Let the river do the work.',
     'desc': ['A set net of lumber, jute nets and stone weights is strung in a straight line between two ends in a river, lake or sea. It is one layer high, unless you pick the far end higher up a bank, up to three. Each block of net takes one set net, and pieces that touch join into one net. The whole net is one catch: it takes fish that swim into it, and over time it fills '
              'with whatever lives there: it depends on the water, the climate and the season, and fresh water gives twice the fish of salt water. In a river, string the net across the current: one lying along it catches a quarter as much. Boats pass '
              'over it. A cast net is thrown by hand into the water for a quick catch; an arc shows where it will land as you wind up. Use it again to reel it in with the fish.'],
     'tasks': [{'item': 'firmanets:set_net'}, {'item': 'firmanets:cast_net'}],
     'rewards': [{'item': 'tfc:powder/salt', 'count': 8}]},
    # TFC: Creepy-crawlies (Unofficial Port), added 2026-12-10
    {'key': 'side_bait', 'x': 4, 'y': 11, 'deps': ['side_rope'], 'shape': 'heart', 'optional': True,
     'title': 'Worms and Bees', 'subtitle': 'Bait for the hook.',
     'desc': ['A worm stick (a knife and two sticks) digs worms out of mud: hold right-click on it, and rain brings '
              'more of them up. A hand net of sticks and wool or silk cloth catches bees, and fish that have ended '
              'up out of the water. Worms and bees are small bait for a fishing rod.'],
     'tasks': [{'item': 'creepycrawliesport:wormstick'}, {'item': 'creepycrawliesport:worm', 'count': 4}],
     'rewards': [{'item': 'creepycrawliesport:net'}]},
    # Firma Salting (Travelboy22), added 2026-12-11
    {'key': 'side_salting_tub', 'x': 8, 'y': 11, 'deps': ['salt'], 'shape': 'heart', 'optional': True,
     'title': 'Salt-Cured', 'subtitle': 'Salt fish, as the Romans did.',
     'desc': ['A salting tub is made from five lumber at a workbench. Fill it with raw fish or meat and one salt for '
              'every two pieces, then seal it. After two days the food is Salt-Cured and keeps four times as long. '
              'Opening the tub early gives your salt back.'],
     'tasks': [{'item': '#firmasalting:salting_tubs', 'title': 'Any salting tub'}],
     'rewards': [{'item': 'tfc:powder/salt', 'count': 8}]},
    {'key': 'side_salt_barrel', 'x': 10, 'y': 11, 'deps': ['side_salting_tub'], 'shape': 'heart', 'optional': True,
     'title': 'Salt Barrel', 'subtitle': 'Pack it down for the winter.',
     'desc': ['A salt barrel is seven lumber around one salt in a crafting grid. Fill it with sixteen salt, as you '
              'would a composter (sneak to pour a whole stack). Once full, put in up to nine stacks of Salt-Cured food and seal it; sealed, the food '
              'keeps for one to two years. Opening the barrel unpacks it.'],
     'tasks': [{'item': '#firmasalting:salt_barrels', 'title': 'Any salt barrel'}]},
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
