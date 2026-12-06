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
                  'Roads, the Via Romana and railways have their own quests in Aes, Ferrum and Vanilla Railways.'],
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:compass'}]},
        # --- Water ----------------------------------------------------------------------------------
        {'key': 'boat', 'deps': ['start'],
         'title': 'Rivers Are Roads',
         'desc': ['A boat of any wood is the fastest way along a river or coast, and it carries you over the sea to '
                  'new land. Lumber and a shovel make one at a workbench.'],
         'tasks': [{'item': '#minecraft:boats'}]},
        # Firma: Civilization (unofficial 1.21.1 port): the shipwright's line, canoe to sloop.
        {'key': 'canoe', 'deps': ['start', 'lapidea.saw'],
         'title': 'The Dugout Canoe', 'guide_page': FG + 'firmacivport/canoe',
         'desc': ['The first real boat of the Copper Age. Lay three stripped logs of a soft wood (pine, spruce, '
                  'fir, sequoia, palm, kapok, mangrove, white cedar or willow) in a row, saw off the tops, carve the '
                  'shape with an axe, then light a fire inside to hollow it out.',
                  'A canoe seats two and is steered from the back. Hold a canoe paddle to make good speed.'],
         'tasks': [{'item': 'firmacivport:canoe_paddle'}]},
        {'key': 'kayak', 'deps': ['canoe'], 'shape': 'heart', 'optional': True,
         'title': 'A Boat You Can Carry', 'guide_page': FG + 'firmacivport/kayak',
         'desc': ['A kayak is made from a large hide soaked waterproof in tallow or olive oil. It is the fastest '
                  'boat for one, and the only one that turns back into an item when you break it, so it comes '
                  'with you over land.'],
         'tasks': [{'item': 'firmacivport:kayak'}]},
        {'key': 'rowboat', 'deps': ['canoe', 'ferrum.wrought_iron'],
         'title': 'Oars and Oarlocks', 'guide_page': FG + 'firmacivport/rowboat',
         'desc': ['The rowboat is built, not crafted: six sloped shipwright\'s scaffolds in a 2 by 3 bed, hardwood '
                  'planks and copper bolts on each (hammer in your off hand), then two oarlocks smithed from wrought '
                  'iron double ingots, and the oars.',
                  'It seats three, or two animals, horses included. You row facing backwards.'],
         'tasks': [{'item': 'alekiships:oarlock'}, {'item': 'alekiships:oar'}]},
        {'key': 'navigation', 'deps': ['rowboat', 'ingenium.brass'], 'shape': 'heart', 'optional': True,
         'title': 'Where in the World', 'guide_page': FG + 'firmacivport/navigation',
         'desc': ['Brass instruments tell you where you are, the way a navigator would: a sextant for latitude, a '
                  'navigator\'s timepiece for longitude and a barometer for altitude. A degree is about 222 '
                  'blocks.'],
         'tasks': [{'item': 'firmacivport:sextant|firmacivport:nav_clock|firmacivport:barometer',
                    'title': 'Any navigation instrument'}]},
        {'key': 'sloop', 'deps': ['rowboat', 'ingenium.steel'], 'shape': 'octagon',
         'title': 'The Sloop', 'subtitle': 'Mare nostrum.', 'guide_page': FG + 'firmacivport/sloop',
         'desc': ['A real ship: a scaffold hull with steel cleats, then built up stage by stage with the items the '
                  'hammer icon asks for, down to sails of wool cloth, jute rope and a steel anchor. It carries seven '
                  'people, thirteen containers and up to six cannons.',
                  'Sailing is a skill: trim the sails to TerraFirmaCraft\'s wind, and drop the anchor to stay put.'],
         'tasks': [{'item': 'alekiships:anchor'}]},
        {'key': 'cannon', 'deps': ['sloop'], 'shape': 'heart', 'optional': True,
         'title': 'Broadside', 'guide_page': FG + 'firmacivport/cannon',
         'desc': ['A cannon barrel is smithed from wrought iron double sheets. Load gunpowder, paper and a '
                  'cannonball, then fire with flint and steel, from a ship\'s deck or from land.'],
         'tasks': [{'item': 'firmacivport:cannon'}]},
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
         'desc': ['A sleeping bag rolls out anywhere and doesn\'t move your spawn point, so you can rest far from '
                  'home without losing your bed there. A hammock does the same between two posts.'],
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
         'desc': ['For goods and long distances, rails beat every road. Vanilla Railways runs carts and steam trains '
                  'on ordinary track from the Iron Age (see its chapter under Opera); Create trains follow in Vapor.'],
         'guide_page': GUIDE + 'railways/overview',
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:rail'}]},
        {'key': 'end', 'deps': ['rowboat', 'animal_cart', 'glider', 'rail'], 'shape': 'gear', 'size': 2.0,
         'title': 'Viator', 'subtitle': 'The traveller.',
         'desc': ['By water, saddle, wheel, wing and rail: the whole province is within reach.'],
         'tasks': [{'type': 'checkmark', 'icon': 'reliable_gliders:glider'}]},
    ],
}
