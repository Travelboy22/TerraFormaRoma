# TerraFormaRoma, by Travelboy22. Chapter: Aetas Lapidea (Stone Age), group "ages".
FG = 'tfc:field_guide tfc:'

CHAPTER = {
    'key': 'lapidea', 'order': 10, 'group': 'ages', 'icon': 'tfc:stone/axe_head/igneous_extrusive',
    'layout': 'auto',  # x/y computed by quest_layout.py
    'title': 'Aetas Lapidea',
    'subtitle': 'The Stone Age: rocks, fire, clay and the first copper.',
    'quests': [
        # --- Rocks and sticks -------------------------------------------------------------------
        {'key': 'rock', 'x': 0, 'y': 0, 'deps': ['welcome.welcome'], 'shape': 'octagon', 'size': 1.5,
         'title': 'Sticks and Stones', 'guide_page': FG + 'getting_started/introduction',
         'subtitle': 'Look down.',
         'desc': ['Loose rocks lie on the ground everywhere. Pick a few up: they are your first tools, '
                  'and the rock type tells you what lies beneath.'],
         'tasks': [{'item': '#tfc:rock_knapping', 'count': 4}]},
        {'key': 'sticks', 'x': 0, 'y': 2, 'deps': ['rock'],
         'title': 'Sticks',
         'desc': ['Break leaves and bushes, or pick up fallen sticks. You need a lot of them: handles, fire, '
                  'and later the pit kiln.'],
         'tasks': [{'item': '#c:rods/wooden', 'count': 8}]},
        {'key': 'knapping', 'x': 2, 'y': 1, 'deps': ['rock', 'sticks'],
         'title': 'Knapping',
         'subtitle': 'Two rocks in hand.',
         'desc': ['Right-click with two loose rocks to knap them into tool heads. A knife head and an axe head come '
                  'first: the knife cuts grass into straw, the axe fells trees. A hammer head comes next: you need it '
                  'for the stone anvil.'],
         'tasks': [{'item': 'tfc:stone/knife_head/igneous_extrusive|tfc:stone/knife_head/igneous_intrusive|'
                            'tfc:stone/knife_head/sedimentary|tfc:stone/knife_head/metamorphic'},
                   {'item': 'tfc:stone/axe_head/igneous_extrusive|tfc:stone/axe_head/igneous_intrusive|'
                            'tfc:stone/axe_head/sedimentary|tfc:stone/axe_head/metamorphic'}]},
        {'key': 'stone_tools', 'x': 4, 'y': 1, 'deps': ['knapping'],
         'title': 'Stone Tools',
         'desc': ['Bind the heads to sticks in your crafting grid. A stone knife and a stone axe will carry you '
                  'through the first days.'],
         'tasks': [{'item': '#c:tools/knife'}, {'item': '#minecraft:axes'}]},
        {'key': 'more_tools', 'x': 4, 'y': 3, 'deps': ['stone_tools'], 'shape': 'heart', 'optional': True,
         'title': 'A Full Kit',
         'desc': ['A stone shovel digs faster, a hoe tills the first field, a javelin keeps wolves honest.'],
         'tasks': [{'item': '#minecraft:shovels'}, {'item': '#minecraft:hoes'}]},
        # --- Survival mechanics ------------------------------------------------------------------
        {'key': 'water', 'x': 2, 'y': -2, 'deps': ['rock'], 'shape': 'circle',
         'title': 'Mechanic: Thirst', 'guide_page': FG + 'food/hydration',
         'desc': ['You must drink. Right-click fresh water with an empty hand. Sea water makes you thirstier.',
                  'Later, a fired jug or a water flask lets you carry water with you.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'food', 'x': 4, 'y': -2, 'deps': ['water'], 'shape': 'circle',
         'title': 'Mechanic: Food and Nutrition', 'guide_page': FG + 'food/decay',
         'desc': ['Food rots. Each food also feeds one or more of five nutrients: grain, fruit, vegetables, '
                  'protein and dairy. A varied diet raises your maximum health.',
                  'Preserving food (drying, salting, smoking, pickling) is one of the great themes of this pack.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'temperature', 'x': 6, 'y': -2, 'deps': ['food'], 'shape': 'circle',
         'title': 'Mechanic: Body Temperature',
         'desc': ['Cold Sweat tracks your body temperature. Winters bite and deserts burn. Clothing, a fire and '
                  'a proper house keep you alive; read the temperature gauge on your screen.',
                  'The arrow over your hotbar shows whether you\'re warming or cooling; hold Shift to see your body '
                  'temperature and where it\'s heading.'],
         'tasks': [{'type': 'checkmark'}]},
        # --- Fire and straw ----------------------------------------------------------------------
        {'key': 'straw', 'x': 6, 'y': 1, 'deps': ['stone_tools'],
         'title': 'Straw', 'subtitle': 'Cut the tall grass.',
         'desc': ['Cutting tall grass with a knife gives straw. Straw roofs, fuels and, above all, builds '
                  'your pit kiln.'],
         'tasks': [{'item': 'tfc:straw', 'count': 16}]},
        {'key': 'firepit', 'x': 6, 'y': 3, 'deps': ['stone_tools'],
         'title': 'Firepit', 'guide_page': FG + 'getting_started/firepit',
         'desc': ['Throw a log, three sticks and a little straw onto one spot of bare ground and light it with a fire '
                  'starter. Each straw makes it likelier to catch. Keep it off dry grass: grass fires spread fast.',
                  'The firepit cooks food, and with a pot or grill on top it becomes your first kitchen.'],
         'tasks': [{'type': 'observation', 'observe': 'tfc:firepit', 'icon': 'tfc:firepit'}]},
        # --- Clay and pottery --------------------------------------------------------------------
        {'key': 'clay', 'x': 8, 'y': 0, 'deps': ['straw'],
         'title': 'Find Clay', 'guide_page': FG + 'getting_started/pottery',
         'subtitle': 'Look for the flowers.',
         'desc': ['Clay hides under grass near water. Certain plants grow only on clay: look for them.'],
         'tasks': [{'item': 'minecraft:clay_ball', 'count': 10}]},
        {'key': 'unfired', 'x': 10, 'y': 0, 'deps': ['clay'],
         'title': 'Shaping Clay',
         'desc': ['Knap clay like rock. Start with a &6vessel&r (it stores and melts metal) and a &6saw blade '
                  'mold&r: your first metal tool will be a saw.'],
         'tasks': [{'item': 'tfc:ceramic/unfired_vessel'}, {'item': 'tfc:ceramic/unfired_saw_blade_mold'}]},
        {'key': 'pit_kiln', 'x': 10, 'y': 2, 'deps': ['unfired', 'firepit'], 'shape': 'octagon',
         'title': 'The Pit Kiln', 'guide_page': FG + 'getting_started/pit_kiln',
         'desc': ['Dig a hole one block deep with solid, non-flammable walls (stone, or dirt without grass) and '
                  'open sky above. Place up to four clay items in it with V, cover them with 8 straw and 8 logs, '
                  'and set it alight. Rain puts it out. A few hours later your pottery is fired.'],
         'tasks': [{'type': 'observation', 'observe': 'tfc:pit_kiln', 'icon': 'tfc:straw'}]},
        {'key': 'fired', 'x': 12, 'y': 2, 'deps': ['pit_kiln'],
         'title': 'Fired Pottery',
         'tasks': [{'item': 'tfc:ceramic/vessel|#tfc:fired_vessels'}, {'item': 'tfc:ceramic/saw_blade_mold'}]},
        {'key': 'jug', 'x': 12, 'y': 4, 'deps': ['pit_kiln'], 'shape': 'heart', 'optional': True,
         'title': 'A Jug of Water',
         'desc': ['A fired jug carries water: no more running to the river.'],
         'tasks': [{'item': 'tfc:ceramic/jug'}]},
        # --- First copper ------------------------------------------------------------------------
        {'key': 'ore', 'x': 12, 'y': 0, 'deps': ['fired'],
         'title': 'Native Copper', 'guide_page': FG + 'getting_started/finding_ores',
         'subtitle': 'Small nuggets on the ground.',
         'desc': ['Small ore pieces lie on the surface above ore veins. Native copper, malachite and tetrahedrite all '
                  'give copper: ten small pieces fill a vessel for one tool.'],
         'tasks': [{'item': '|'.join(f'tfc:ore/{g}_{o}' for o in ('native_copper', 'malachite', 'tetrahedrite') for g in ('small', 'poor', 'normal', 'rich')), 'title': 'Copper ore', 'count': 10}]},
        {'key': 'saw', 'x': 14, 'y': 1, 'deps': ['ore'],
         'title': 'The First Metal Tool',
         'desc': ['Fire your vessel full of copper in a pit kiln (a firepit is not hot enough) and pour it into the saw '
                  'blade mold. Put the blade on a stick in the crafting grid: that is your copper saw. A saw turns logs '
                  'into lumber.'],
         'tasks': [{'item': '#c:tools/saw'}]},
        {'key': 'workbench', 'x': 16, 'y': 1, 'deps': ['saw'],
         'title': 'A Proper Workbench',
         'desc': ['Four lumber make a plank and four planks make a workbench: the full crafting grid at last.'],
         'tasks': [{'item': '#tfc:workbenches|#c:player_workstations/crafting_tables'}]},
        # --- Copper anvil (capstone) -------------------------------------------------------------
        {'key': 'ingots', 'x': 14, 'y': 3, 'deps': ['saw'],
         'title': 'Copper Ingots', 'guide_page': FG + 'getting_started/primitive_anvils',
         'desc': ['Cast copper into ingot molds. To make an anvil you need to weld ingots together, '
                  'and for that you need a stone anvil and a forge.'],
         'tasks': [{'item': 'tfc:metal/ingot/copper', 'count': 4}]},
        {'key': 'rock_anvil', 'x': 16, 'y': 3, 'deps': ['ingots'],
         'title': 'The Stone Anvil',
         'desc': ['Right-click a raw igneous rock block with a stone hammer to make a stone anvil. It can weld '
                  'ingots, but it cannot shape metal yet.'],
         'tasks': [{'type': 'observation', 'observe': '#tfc:anvils', 'icon': 'tfc:rock/anvil/granite'}]},
        {'key': 'forge', 'x': 14, 'y': 5, 'deps': ['ingots'],
         'title': 'Charcoal and the Forge', 'guide_page': FG + 'metalworking/charcoal_forge',
         'desc': ['To weld you need more heat than a firepit gives. Make charcoal first: sneak and place logs as a '
                  'log pile, light it, and cover every side with dirt or stone. When the smoke stops, dig out the '
                  'charcoal with a shovel.',
                  'Lay seven or eight charcoal in a pit walled with five stone blocks (four sides and below), keep '
                  'the block above open to the sky, and light it: that is a charcoal forge.'],
         'tasks': [{'item': 'minecraft:charcoal', 'count': 8},
                   {'type': 'observation', 'observe': 'tfc:charcoal_forge', 'icon': 'tfc:powder/charcoal'}]},
        {'key': 'double_ingot', 'x': 16, 'y': 5, 'deps': ['rock_anvil', 'forge'],
         'title': 'Welding Copper',
         'desc': ['Heat two copper ingots in your charcoal forge. Put them on the stone anvil with flux and weld them '
                  'into a double ingot. Flux is fluxstone (limestone, dolomite, chalk or marble) crushed with a hammer '
                  'in the crafting grid.'],
         'tasks': [{'item': 'tfc:metal/double_ingot/copper', 'count': 7}]},
        {'key': 'copper_anvil', 'x': 18, 'y': 4, 'deps': ['double_ingot'], 'shape': 'gear', 'size': 2.0,
         'title': 'The Copper Anvil',
         'subtitle': 'The Stone Age is over.',
         'desc': ['Seven double ingots make a copper anvil. With it you can shape metal into anything: tools, '
                  'sheets, rods. The Bronze Age begins.'],
         'tasks': [{'item': 'tfc:metal/anvil/copper'}]},
    ],
}
