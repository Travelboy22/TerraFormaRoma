# TerraFormaRoma, by Travelboy22. Chapter: Tips (group "tips"). Optional, no gates beyond Welcome.
FG = 'tfc:field_guide tfc:'

CHAPTER = {
    'key': 'tips', 'order': 95, 'group': 'tips', 'icon': 'tfc:torch',
    'layout': 'radial',  # x/y computed by quest_layout.py
    'title': 'Consilia',
    'subtitle': 'Tips for staying alive and comfortable.',
    'quests': [
        {'key': 'start', 'x': 0, 'y': 0, 'deps': ['welcome.welcome'], 'shape': 'circle',
         'title': 'About This Chapter',
         'desc': ['Nothing here is required. These are things players often wish they had known sooner.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'sleep', 'x': 2, 'y': -1, 'deps': ['start'], 'shape': 'circle', 'guide_page': FG + 'getting_started/a_place_to_sleep',
         'title': 'A Place to Sleep',
         'desc': ['A thatch bed or a Comforts sleeping bag lets you skip the night. Nights are dangerous '
                  'early on: be inside before dark.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'clothing', 'x': 2, 'y': 1, 'deps': ['start'], 'shape': 'circle',
         'title': 'Dress for the Weather',
         'desc': ['Cold Sweat counts cloth and leather as insulation. Wool for the north, light linen or '
                  'burlap for the south. A fire, a torch or a hot item in hand also warms you.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'backpack', 'x': 4, 'y': -1, 'deps': ['start'], 'shape': 'heart', 'optional': True,
         'title': 'A Backpack', 'desc': ['Sophisticated Backpacks carry more and, with upgrades, pick up, sort '
                                         'and stack your goods. Their own chapter is under Opera.'],
         'tasks': [{'item': 'sophisticatedbackpacks:backpack'}]},
        {'key': 'map', 'x': 4, 'y': 1, 'deps': ['start'], 'shape': 'circle',
         'title': 'Maps and Waypoints',
         'desc': ['Xaero\'s minimap is always on screen; press M for the world map. Press U for waypoints, or '
                  'right-click the world map to add one. Mark your claims: clay, ore veins, good river sites for mills.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'carry', 'x': 6, 'y': 0, 'deps': ['start'], 'shape': 'circle',
         'title': 'Carry On',
         'desc': ['Shift-right-click a chest with empty hands to pick it up, contents and all. Moving house '
                  'has never been easier.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'emi', 'x': 6, 'y': 2, 'deps': ['start'], 'shape': 'circle',
         'title': 'Looking Things Up',
         'desc': ['EMI (the item list on the right) shows every recipe: press R on an item for recipes, U '
                  'for uses. Hold W over a Create item to see its Ponder animation. The Field Guide covers '
                  'everything TerraFirmaCraft.',
                  'Looking up an ore, a nugget or kaolin clay in EMI also opens an Ore Vein page (Firma Veins): '
                  'which rocks it lies in, at what depth and how rich.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'temperature_trend', 'x': 8, 'y': 1, 'deps': ['start'], 'shape': 'circle',
         'title': 'Warmer or Colder?',
         'desc': ['The face in the body temperature gauge over your hotbar is an arrow (Temperature Trend): up if '
                  'you are warming, down if you are cooling, double if fast. Hold Shift to read your temperature '
                  'now and where it is heading.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'world_viewer', 'x': 8, 'y': -1, 'deps': ['start'], 'shape': 'circle',
         'title': 'The Lie of the Land',
         'desc': ['Press J for the world viewer (TFC GenViewer): biomes, rock, rainfall and temperature for the '
                  'whole world. An arrow marks where you are. Click a spot for its coordinates, again for its '
                  'biome, and again for its temperature over the year at sea level. Winter Low and Summer High '
                  'show where it freezes and where it bakes.'],
         'tasks': [{'type': 'checkmark'}]},
    ],
}
