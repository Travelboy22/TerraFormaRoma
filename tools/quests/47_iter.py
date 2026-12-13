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
        # Firma Post (Travelboy22, fork of Mighty Mail), added 2026-12-11
        {'key': 'cursus_publicus', 'deps': ['start'], 'shape': 'heart', 'optional': True,
         'title': 'Cursus Publicus', 'subtitle': 'The imperial post.', 'guide_page': FG + 'firmapost/mailbox',
         'desc': ['Six lumber and a wrought iron ingot make a mailbox; six stone bricks and a bronze ingot make a '
                  'Roman one. Place it and name it (sneak and use it with an empty hand to rename it later), then send from a post box (lumber and a wrought iron sheet, or '
                  'bricks and a bronze sheet).',
                  'Pick a mailbox from the list and write your message. A letter costs one sheet of paper, put in the '
                  'small slot below the send button; a parcel, wrapped in burlap, carries up to six stacks.'],
         'tasks': [{'item': '#firmapost:mailboxes', 'title': 'Any mailbox'},
                   {'item': '#firmapost:post_boxes', 'title': 'Any post box'}]},
        # Firma Fins (Travelboy22), added 2026-12-11
        {'key': 'flippers', 'deps': ['start'], 'shape': 'heart', 'optional': True,
         'title': 'Wooden Flippers', 'guide_page': FG + 'crafting/flippers',
         'desc': ['Lumber, leather and glue, shaped with a knife, make a pair of wooden flippers. Wear them on your '
                  'feet, in the boots slot or the Curios feet slot. Sprint-swimming with them is much faster, and '
                  'walking under water a little faster, but they slow you down on land. River currents do not push you while you wear them. They wear only while you '
                  'swim; lumber in a crafting grid repairs them.'],
         'tasks': [{'item': '#firmafins:flippers', 'title': 'Any wooden flippers'}]},
        # Firma: Civilization (Unofficial Port): the shipwright's line, canoe to sloop. Boats are
        # built in the world, not crafted, so their quests ask for the parts and end in a checkmark.
        {'key': 'canoe_paddle', 'deps': ['start'],
         'title': 'A Paddle', 'guide_page': FG + 'firmacivport/canoe',
         'desc': ['Lumber on a stick makes a canoe paddle. Hold it in a canoe to make good speed; two paddlers go '
                  'faster still.'],
         'tasks': [{'item': 'firmacivport:canoe_paddle'}]},
        {'key': 'canoe', 'deps': ['canoe_paddle', 'lapidea.saw'],
         'title': 'The Dugout Canoe', 'guide_page': FG + 'firmacivport/canoe',
         'desc': ['The first real boat, from the Copper Age. Lay three stripped logs of a soft wood (pine, spruce, '
                  'Douglas fir, sequoia, palm, kapok, mangrove, white cedar or willow) end to end, saw off their '
                  'tops, carve the shape with an axe, then light a fire inside to hollow it out. The burning takes '
                  'as long as a pit kiln.',
                  'A canoe seats two and is steered from the back. Put a chest or a barrel in the front seat to '
                  'carry cargo.'],
         'tasks': [{'type': 'checkmark', 'icon': 'firmacivport:canoe_with_paddle_icon_only'}]},
        {'key': 'waterproof_hide', 'deps': ['canoe'], 'optional': True,
         'title': 'Waterproof Hide', 'guide_page': FG + 'firmacivport/kayak',
         'desc': ['Soak a large prepared hide in a barrel of tallow or olive oil, or work eight beeswax into it, to '
                  'make it shed water.'],
         'tasks': [{'item': 'firmacivport:large_waterproof_hide'}]},
        {'key': 'kayak', 'deps': ['waterproof_hide'], 'shape': 'heart', 'optional': True,
         'title': 'A Boat You Can Carry', 'guide_page': FG + 'firmacivport/kayak',
         'desc': ['Two waterproof hides on a lumber frame, laced with string, make a kayak; lumber on both ends of '
                  'a stick makes its double paddle. It is the fastest boat for one, and the only boat that turns '
                  'back into an item when you break it, so it comes with you over land.'],
         'tasks': [{'item': 'firmacivport:kayak'}, {'item': 'firmacivport:kayak_paddle'}]},
        # The rowboat (Iron Age)
        {'key': 'scaffolding', 'deps': ['canoe'],
         'title': 'Shipwright\'s Scaffolding', 'guide_page': FG + 'firmacivport/rowboat',
         'desc': ['Bigger boats are built on scaffolding: seven lumber make a sloped shipwright\'s scaffold. A '
                  'rowboat needs six, placed facing inward in a 2 by 3 bed by the water.'],
         'tasks': [{'item': 'firmacivport:watercraft_frame_angled', 'count': 6}]},
        {'key': 'copper_bolts', 'deps': ['scaffolding'],
         'title': 'Copper Bolts', 'guide_page': FG + 'firmacivport/rowboat',
         'desc': ['A copper ingot on the anvil gives four copper bolts. Each scaffold takes four planks of a strong '
                  'hardwood (acacia, ash, aspen, birch, blackwood, chestnut, hickory, maple, oak, rosewood or '
                  'sycamore) and then four bolts, driven in with a hammer in your off hand.'],
         'tasks': [{'item': 'firmacivport:copper_bolt', 'count': 24}]},
        {'key': 'oarlocks', 'deps': ['copper_bolts', 'ferrum.wrought_iron'],
         'title': 'Oars and Oarlocks', 'guide_page': FG + 'firmacivport/rowboat',
         'desc': ['Two oarlocks, smithed from wrought iron double ingots, go in the middle of the finished hull. Two '
                  'sticks and lumber make an oar; set one in each oarlock.'],
         'tasks': [{'item': 'alekiships:oarlock', 'count': 2}, {'item': 'alekiships:oar', 'count': 2}]},
        {'key': 'rowboat', 'deps': ['oarlocks'], 'shape': 'octagon',
         'title': 'The Rowboat', 'guide_page': FG + 'firmacivport/rowboat',
         'desc': ['With planks, bolts and oarlocks in place the frames come together into a hull. The rowboat seats '
                  'three, or two animals (horses included), with room for two more containers at the stern. You row '
                  'facing backwards; third-person view helps.'],
         'tasks': [{'type': 'checkmark', 'icon': 'alekiships:rowboat_icon_only'}]},
        {'key': 'cargo', 'deps': ['rowboat'], 'shape': 'heart', 'optional': True,
         'title': 'Cargo and Moorings', 'guide_page': FG + 'firmacivport/watercraft',
         'desc': ['Any seat but the pilot\'s can hold a chest, a barrel, a large vessel, a workbench or an anvil: '
                  'right-click the seat with it, and right-click again to open it. Break it to take it back.',
                  'Tie a lead to a boat\'s cleat to tow it, pull it ashore or moor it to a fence; two leads to two '
                  'fences hold a big ship at a dock. Paint a built boat with dye.'],
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:lead'}]},
        # The sloop (Steel Age)
        {'key': 'hull', 'deps': ['rowboat', 'ingenium.steel'],
         'title': 'A Ship\'s Hull', 'guide_page': FG + 'firmacivport/sloop',
         'desc': ['The sloop is four blocks wide and over eight long. Its hull is built like the rowboat\'s from '
                  'sloped and flat scaffolding (two sloped scaffolds make two flat ones), with hardwood planks and '
                  'copper bolts, and four steel cleats smithed from steel double ingots.'],
         'tasks': [{'item': 'firmacivport:watercraft_frame_flat'}, {'item': 'alekiships:cleat', 'count': 4}]},
        {'key': 'rigging', 'deps': ['hull'],
         'title': 'Sails and Rigging', 'guide_page': FG + 'firmacivport/sloop',
         'desc': ['Wool cloth and string make a small sail (the jib); three small sails and string make a medium one '
                  '(the mainsail). Nine jute fibre twist into a coil of rope; the rigging takes eight.'],
         'tasks': [{'item': 'firmacivport:small_triangular_sail'}, {'item': 'firmacivport:medium_triangular_sail'},
                   {'item': 'firmacivport:rope_coil', 'count': 8}]},
        {'key': 'anchor', 'deps': ['hull'],
         'title': 'The Anchor', 'guide_page': FG + 'firmacivport/sloop',
         'desc': ['A steel double sheet on the anvil becomes an anchor. Lowered from the windlass it holds the ship '
                  'still, as long as it reaches the sea floor and the sails are furled.'],
         'tasks': [{'item': 'alekiships:anchor'}]},
        {'key': 'sloop', 'deps': ['rigging', 'anchor'], 'shape': 'octagon', 'size': 1.5,
         'title': 'The Sloop', 'subtitle': 'Mare nostrum.', 'guide_page': FG + 'firmacivport/sloop',
         'desc': ['Once the hull is done, look for the blue hammer icon and add what it shows, stage by stage: '
                  'stripped logs for keel, mast, boom and bowsprit, twenty planks of deck, lumber railings, the '
                  'sails, the rope and the anchor. All of one wood.',
                  'It carries seven people, thirteen containers and up to six cannons. Sailing is a skill: set the '
                  'sails with forward and back against TerraFirmaCraft\'s wind, shown on screen while you steer.'],
         'tasks': [{'type': 'checkmark', 'icon': 'alekiships:sloop_icon_only'}]},
        {'key': 'cannon', 'deps': ['sloop'], 'shape': 'heart', 'optional': True,
         'title': 'Broadside', 'guide_page': FG + 'firmacivport/cannon',
         'desc': ['Three cannon barrels (wrought iron double sheets), lumber and wrought iron rods make a cannon. Load '
                  'gunpowder, unrefined paper and a cannonball (a wrought iron double ingot), then fire with flint and '
                  'steel, from a ship\'s deck or from land.'],
         'tasks': [{'item': 'firmacivport:cannon'}, {'item': 'alekiships:cannonball'}]},
        # Navigation: no coordinates at sea without instruments (the pack keeps F3 and the minimap, but
        # these are the period way).
        {'key': 'compass', 'deps': ['canoe'], 'shape': 'heart', 'optional': True,
         'title': 'True North', 'guide_page': FG + 'firmacivport/navigation',
         'desc': ['A compass, made the TerraFirmaCraft way, always points north.'],
         'tasks': [{'item': 'firmacivport:firmaciv_compass'}]},
        {'key': 'sextant', 'deps': ['compass', 'ingenium.brass'], 'optional': True,
         'title': 'The Sextant', 'guide_page': FG + 'firmacivport/navigation',
         'desc': ['Smith an unfinished sextant from a brass double ingot and finish it at the workbench. Use it to '
                  'read your latitude from the sun or the pole star: 0 degrees at the equator, 90 at the poles.'],
         'tasks': [{'item': 'firmacivport:sextant'}]},
        {'key': 'nav_clock', 'deps': ['sextant'], 'optional': True,
         'title': 'The Navigator\'s Timepiece', 'guide_page': FG + 'firmacivport/navigation',
         'desc': ['From a brass double sheet: a clock that keeps the time at the prime meridian, and so gives your '
                  'longitude. A degree is about 222 blocks.'],
         'tasks': [{'item': 'firmacivport:nav_clock'}]},
        {'key': 'barometer', 'deps': ['sextant'], 'optional': True,
         'title': 'The Barometer', 'guide_page': FG + 'firmacivport/navigation',
         'desc': ['From a brass sheet: it reads the air pressure, and so your height above the sea.'],
         'tasks': [{'item': 'firmacivport:barometer'}]},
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
        {'key': 'end', 'deps': ['rowboat', 'animal_cart', 'glider', 'rail'], 'shape': 'gear', 'size': 2.0,
         'title': 'Viator', 'subtitle': 'The traveller.',
         'desc': ['By water, saddle, wheel, wing and rail: the whole province is within reach.'],
         'tasks': [{'type': 'checkmark', 'icon': 'reliable_gliders:glider'}]},
    ],
}
