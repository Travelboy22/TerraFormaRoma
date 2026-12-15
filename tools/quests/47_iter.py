# TerraFormaRoma, by Travelboy22. Chapter: Iter (travel), group "province": boats, horses, carts, gliders and
# the gear for long journeys. Roads, Via Romana, railways and horse armour have their own quests elsewhere; this
# chapter points to them.
GUIDE = 'patchouli:liber_coloni patchouli:'
FG = 'tfc:field_guide tfc:'

CHAPTER = {
    'key': 'iter', 'order': 47, 'group': 'province', 'icon': 'reliable_gliders:glider',
    'layout': 'auto',  # x/y computed by quest_layout.py
    'title': 'Iter',
    'subtitle': 'Getting around: water, saddle, wheel, wing and rail.',
    'quests': [
        {'key': 'start', 'deps': ['welcome.welcome'], 'shape': 'octagon', 'size': 1.5,
         'title': 'Iter', 'subtitle': 'The journey.', 'guide_page': GUIDE + 'beginning/travel',
         'desc': ['A TFC world is large, and the best ore, climate and soil are rarely next to your first camp. '
                  'This chapter collects every way the pack has of getting around, from a dugout boat to the '
                  'railway.',
                  'Roads, the Via Romana and railways have their own quests in Aes, Ferrum and Traveler\'s Railways.'],
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:compass'}]},
        # --- Water ----------------------------------------------------------------------------------
        {'key': 'boat', 'deps': ['start'],
         'title': 'Rivers Are Roads',
         'desc': ['A boat of any wood is the fastest way along a river or coast, and it carries you over the sea to '
                  'new land. Five planks of one wood, laid in a U, make one at a workbench.'],
         'tasks': [{'item': '#minecraft:boats'}]},
        # --- Saddle ---------------------------------------------------------------------------------
        {'key': 'horse', 'deps': ['start'],
         'title': 'A Horse of Your Own',
         'desc': ['Wild horses, donkeys and mules roam temperate grassland and plains. Feed one until it trusts you, '
                  'then ride it with a saddle knapped from leather.',
                  'Via Equina gives horses gaits: walk, trot, canter and gallop, changed with Z and X.'],
         'tasks': [{'item': 'minecraft:saddle'}]},
        {'key': 'flask', 'deps': ['horse'], 'shape': 'heart', 'optional': True,
         'title': 'Water for the Road',
         'desc': ['A leather flask carries water for days away from rivers; thirst is the first thing to end a '
                  'journey. An iron flask holds more and lasts longer.'],
         'tasks': [{'item': 'waterflasks:leather_flask|waterflasks:iron_flask|waterflasks:red_steel_flask'}]},
        {'key': 'sleeping_bag', 'deps': ['horse'], 'shape': 'heart', 'optional': True,
         'title': 'A Bed on the Road',
         'desc': ['A sleeping bag rolls out anywhere and doesn\'t move your spawn point, so you can rest far from home '
                  'without losing your bed there. A hammock lets you rest through the day instead.'],
         'tasks': [{'item': '#comforts:sleeping_bags'}]},
        # --- Wheel ----------------------------------------------------------------------------------
        {'key': 'hand_cart', 'deps': ['start'],
         'title': 'The Hand Cart',
         'desc': ['A hand cart is pulled by you: a chest on two wheels for moving a load across camp, from the mine '
                  'to the forge. A supply cart (Aes) is pulled by a horse and carries much more.'],
         'tasks': [{'item': '#tfcastikorcarts:hand_cart'}]},
        {'key': 'animal_cart', 'deps': ['hand_cart', 'horse'],
         'title': 'Riding in Style',
         'desc': ['An animal cart carries passengers behind a horse, donkey or mule. Hitch it, climb in and take a '
                  'friend along the road.'],
         'tasks': [{'item': '#tfcastikorcarts:animal_cart'}]},
        {'key': 'map', 'deps': ['start'], 'shape': 'heart', 'optional': True,
         'title': 'Charting the Way',
         'desc': ['A charting map from Via Romana marks the roads you have built and lets you travel along them '
                  'quickly. The minimap (M for the full map) and the world viewer (J) show the land around you.'],
         'tasks': [{'item': 'via_romana:charting_map'}]},
        # --- Wing -----------------------------------------------------------------------------------
        {'key': 'glider', 'deps': ['start', 'aes.start'], 'shape': 'octagon',
         'title': 'The Glider', 'subtitle': 'Archimedes would approve.',
         'desc': ['Three wool cloth stretched over a lumber frame, with yarn and sticks. Hold it and jump from a '
                  'height, or jump again while falling, and glide instead of falling. It wears down while you fly and '
                  'is mended with wool cloth.',
                  'Warm air rising from fire and lava lifts you higher. It can be dyed, and worn on your back.'],
         'tasks': [{'item': 'reliable_gliders:glider'}]},
        # --- Rail -----------------------------------------------------------------------------------
        {'key': 'rail', 'deps': ['animal_cart'],
         'title': 'By Rail',
         'desc': ['For goods and long distances, rails beat every road. Traveler\'s Railways carts run on ordinary track '
                  'from the Iron Age; its steam trains need steel (Ingenium). See its chapter under Opera; Create '
                  'trains follow in Vapor.'],
         'guide_page': GUIDE + 'railways/overview',
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:rail'}]},
        {'key': 'end', 'deps': ['firmaciv.rowboat', 'animal_cart', 'glider', 'rail'], 'shape': 'gear', 'size': 2.0,
         'title': 'Viator', 'subtitle': 'The traveller.',
         'desc': ['By water, saddle, wheel, wing and rail: the whole province is within reach.'],
         'tasks': [{'type': 'checkmark', 'icon': 'reliable_gliders:glider'}]},
    ],
}
