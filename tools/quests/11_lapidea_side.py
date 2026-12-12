# TerraFormaRoma, by Travelboy22. Side quests for Aetas Lapidea (Stone Age). Optional, heart-shaped.
FG = 'tfc:field_guide tfc:'

EXTEND = {'chapter': 'lapidea', 'quests': [
    {'key': 'side_forage', 'x': 0, 'y': 7, 'deps': ['rock'], 'shape': 'heart', 'optional': True,
     'title': 'Forager', 'guide_page': FG + 'the_world/wild_fruits',
     'desc': ['Berry bushes and fruit trees feed you before your first harvest. Fruit rots fast: eat it first.'],
     'tasks': [{'item': '#c:foods/fruit', 'count': 8}]},
    {'key': 'side_soup', 'x': 2, 'y': 7, 'deps': ['side_forage', 'firepit'], 'shape': 'heart', 'optional': True,
     'title': 'A Pot of Soup', 'guide_page': FG + 'food/pot',
     'desc': ['A fired pot over a firepit turns a handful of scraps into soup: more nutrition from less food.'],
     'tasks': [{'item': 'tfc:food/grain_soup|tfc:food/fruit_soup|tfc:food/vegetables_soup|tfc:food/protein_soup|'
                        'tfc:food/dairy_soup'}]},
    {'key': 'side_bed', 'x': 4, 'y': 7, 'deps': ['straw'], 'shape': 'heart', 'optional': True,
     'title': 'A Thatch Bed', 'guide_page': FG + 'getting_started/a_place_to_sleep',
     'desc': ['Thatch and a hide make a rough bed: sleep through the dangerous nights.'],
     'tasks': [{'item': 'tfc:thatch_bed'}]},
    {'key': 'side_vessel', 'x': 6, 'y': 7, 'deps': ['fired'], 'shape': 'heart', 'optional': True,
     'title': 'Large Vessels', 'desc': ['A large vessel stores nine stacks and keeps food a little longer.'],
     'tasks': [{'item': 'tfc:ceramic/large_vessel'}]},
    {'key': 'side_torch', 'x': 8, 'y': 7, 'deps': ['firepit'], 'shape': 'heart', 'optional': True,
     'title': 'Light in the Dark', 'desc': ['Torches burn out in TFC. Carry spares.'],
     'tasks': [{'item': 'tfc:torch', 'count': 16}]},
    {'key': 'side_fishing', 'x': 10, 'y': 7, 'deps': ['saw'], 'shape': 'heart', 'optional': True,
     'title': 'Gone Fishing', 'guide_page': FG + 'food/fishing',
     'desc': ['A copper fishing rod with bait catches fish in lakes and rivers: protein without a hunt.',
              'A tackle basket (five straw and two jute fiber) holds nine stacks of hooks, bait, lines and floats. Sneak and use it to set it down.'],
     'tasks': [{'item': 'tfc:metal/fishing_rod/copper'}, {'item': '#c:foods/raw_fish'}]},
    {'key': 'side_stack', 'x': 12, 'y': 7, 'deps': ['rock'], 'shape': 'circle', 'optional': True,
     'title': 'Tip: Piles on the Ground',
     'desc': ['Press the place-item key (default V) with an item to set it on the ground. Click again to add the '
              'whole stack; shift-click takes it all back. Handy for drying racks of stuff and for pit kilns.'],
     'tasks': [{'type': 'checkmark'}]},
]}
