# TerraFormaRoma, by Travelboy22. Chapter: Welcome (group "start").
FG = 'tfc:field_guide tfc:'

CHAPTER = {
    'key': 'welcome', 'order': 0, 'group': 'start', 'icon': 'terraforma:imperial_charter',
    'layout': 'auto',  # x/y computed by quest_layout.py
    'title': 'Ave, Colonus!',
    'subtitle': 'Start here.',
    'quests': [
        {'key': 'welcome', 'x': 0, 'y': 0, 'shape': 'gear', 'size': 1.5,
         'title': 'Welcome to TerraFormaRoma',
         'subtitle': 'From a handful of flint to a province of your own.',
         'desc': [
             'This is TerraFirmaCraft: the world is harsh, food rots, metal must be smelted, worked and welded by hand.',
             'Your road leads from the Stone Age through bronze and iron to Roman engineering, steam and railways. '
             'At the end waits the &6Horreum&r: a great warehouse your trains keep full.',
             'There are no voltage tiers and no machines for their own sake. Every age gives you something new to do: '
             'farm, mill, press, preserve, age, build and move goods across your land.',
         ],
         'guide_page': [FG + 'getting_started/introduction', 'patchouli:liber_coloni patchouli:start/welcome'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'field_guide', 'x': 2, 'y': -1, 'shape': 'circle', 'deps': ['welcome'],
         'title': 'The Field Guide', 'guide_page': FG + 'getting_started/introduction',
         'subtitle': 'Read it. Really.',
         'desc': [
             'TerraFirmaCraft ships a complete handbook, the &6Field Guide&r. The quests point you to the right page '
             'instead of repeating it: click the gold &6Read more&r line in a quest to open its page.',
             'It is not an item: open it from the book tab on the side of your inventory screen.',
         ],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'liber_coloni', 'x': 2, 'y': 0, 'shape': 'circle', 'deps': ['welcome'],
         'title': 'Liber Coloni', 'guide_page': 'patchouli:liber_coloni patchouli:start/welcome',
         'subtitle': "This pack's own book.",
         'desc': [
             "You also carry &6Liber Coloni&r, the colonist's book of TerraFormaRoma: what this pack changes, how "
             "its machines and Travelboy22's mods work, and the settings worth knowing.",
             'Lost it? A book and red dye make a new one.',
         ],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'where_you_start', 'x': 4, 'y': 2, 'shape': 'circle', 'deps': ['welcome'],
         'title': 'Where You Start', 'guide_page': 'patchouli:liber_coloni patchouli:beginning/spawn',
         'subtitle': 'The climate is your first choice.',
         'desc': [
             'When you create a world, the &6Spawn&r button on the Game tab picks the climate you start in: '
             'temperate Latium (the default), tropical Aethiopia, desert Aegyptus, cold Germania, polar Thule, or '
             "TFC's own spawn.",
             'With any climate but TFC\'s own you start on gentle mainland (plains, rolling hills or a river valley), never on a volcano or island. In TFC it gets warmer the further south (towards +Z) you go. For your whole first day Cold Sweat leaves '
             'you alone, so you have time to make a fire and a shelter.',
         ],
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:compass'}]},
        {'key': 'ages', 'x': 2, 'y': 1, 'shape': 'circle', 'deps': ['welcome'],
         'title': 'How the Ages Work',
         'desc': [
             'Progress is measured in &6anvils&r, as the Romans measured it in metal. Each age opens with a new anvil: '
             'copper, bronze, wrought iron, steel and black steel.',
             'Square quests are the main road. &dOctagons&r open a new age, &6gears&r close one, &chearts&r are optional '
             'side roads and &bcircles&r explain a mechanic. Side chapters (Agricultura, tips) follow the same anvils.',
         ],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'teams', 'x': 4, 'y': 0, 'shape': 'circle', 'deps': ['field_guide', 'ages'], 'optional': True,
         'title': 'Playing Together',
         'desc': [
             'Quests are shared per team. Make a team with &6/ftbteams party create&r and invite friends; everyone '
             'in it shares quest progress.',
             'To play with friends without a server, open your world to LAN: e4mc gives you an address anyone '
             'can join from anywhere.',
         ],
         'tasks': [{'type': 'checkmark'}]},
    ],
}
