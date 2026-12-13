# TerraFormaRoma, by Travelboy22. Chapter: Ferrum (Iron Age), group "ages".
FG = 'tfc:field_guide tfc:'
IRON_ORES = ('tfc:ore/small_hematite|tfc:ore/normal_hematite|tfc:ore/small_limonite|tfc:ore/normal_limonite|'
             'tfc:ore/small_magnetite|tfc:ore/normal_magnetite')

CHAPTER = {
    'key': 'ferrum', 'order': 30, 'group': 'ages', 'icon': 'tfc:metal/anvil/wrought_iron',
    'layout': 'auto',  # x/y computed by quest_layout.py
    'title': 'Ferrum',
    'subtitle': 'The Iron Age: the bloomery, wrought iron and the first machines turned by horses and water.',
    'quests': [
        {'key': 'start', 'x': 0, 'y': 0, 'deps': ['aes.end'], 'shape': 'octagon', 'size': 1.5,
         'title': 'Iron Ore', 'guide_page': FG + 'the_world/ores_and_minerals',
         'desc': ['Hematite, limonite and magnetite all give iron, but iron melts far hotter than copper. Melted, it '
                  'only gives brittle cast iron: usable iron must be smelted in a bloomery and hammered.'],
         'tasks': [{'item': IRON_ORES, 'count': 16}]},
        {'key': 'charcoal', 'x': 0, 'y': 2, 'deps': ['start'],
         'title': 'A Charcoal Pit', 'guide_page': FG + 'metalworking/charcoal_pit',
         'desc': ['A bloomery eats charcoal by the stack. Burn many charcoal pits, as you did for your forge: '
                  'log piles covered with dirt or stone, set alight.'],
         'tasks': [{'item': 'minecraft:charcoal', 'count': 32}]},
        {'key': 'bellows', 'x': 2, 'y': 2, 'deps': ['charcoal'],
         'title': 'Bellows', 'guide_page': FG + 'metalworking/bellows',
         'desc': ['Bellows push air into a firepit, forge or blast furnace and make it burn hotter.'],
         'tasks': [{'item': 'tfc:bellows'}]},
        {'key': 'bloomery', 'x': 2, 'y': 0, 'deps': ['start'],
         'title': 'The Bloomery', 'guide_page': FG + 'metalworking/bloomery',
         'desc': ['A bloomery is a chimney of stone bricks around a bloomery door. Fill it with ore and '
                  'charcoal in equal parts, light it and wait.'],
         'tasks': [{'item': 'tfc:bloomery'}]},
        {'key': 'bloom', 'x': 4, 'y': 1, 'deps': ['bloomery', 'bellows'],
         'title': 'Raw Iron Bloom',
         'desc': ['The bloomery leaves a spongy lump of iron and slag. Hammer it on the anvil, while hot, into '
                  'a refined bloom, then into wrought iron.'],
         'tasks': [{'item': 'tfc:raw_iron_bloom'}, {'item': 'tfc:refined_iron_bloom'}]},
        {'key': 'wrought_iron', 'x': 6, 'y': 1, 'deps': ['bloom'],
         'title': 'Wrought Iron',
         'tasks': [{'item': 'tfc:metal/ingot/wrought_iron', 'count': 14}]},
        {'key': 'iron_anvil', 'x': 8, 'y': 1, 'deps': ['wrought_iron'], 'shape': 'gear', 'size': 2.0,
         'title': 'The Wrought Iron Anvil', 'subtitle': 'Tier III.',
         'desc': ['Wrought iron tools, armour and, above all, the first real machines. Iron is the backbone '
                  'of everything that follows.'],
         'tasks': [{'item': 'tfc:metal/anvil/wrought_iron'}]},
        {'key': 'iron_tools', 'x': 8, 'y': 3, 'deps': ['wrought_iron'], 'shape': 'heart', 'optional': True,
         'title': 'Iron Tools and Armour',
         'tasks': [{'item': 'tfc:metal/pickaxe/wrought_iron'}, {'item': 'tfc:metal/helmet/wrought_iron'}]},
        # --- Horse power: the first machines -------------------------------------------------------
        {'key': 'andesite_alloy', 'x': 4, 'y': 4, 'deps': ['aes.end'],
         'title': 'Andesite Alloy', 'subtitle': 'The stuff machines are made of.',
         'desc': ['Four loose andesite, a tin ingot and flux make andesite alloy: the frame and shafts of '
                  'every Create machine. Andesite is common where volcanic rock lies.'],
         'tasks': [{'item': 'create:andesite_alloy', 'count': 8}]},
        {'key': 'shafts', 'x': 6, 'y': 4, 'deps': ['andesite_alloy'],
         'title': 'Shafts and Cogs',
         'desc': ['Shafts carry rotation, cogwheels change its direction and speed. Create\'s Ponder screens '
                  '(hold W over an item) show how every machine works.'],
         'tasks': [{'item': 'create:shaft', 'count': 8}, {'item': 'create:cogwheel', 'count': 4}]},
        {'key': 'horse_crank', 'x': 8, 'y': 5, 'deps': ['shafts'], 'shape': 'octagon',
         'title': 'The Horse Crank', 'subtitle': 'Your first engine has four legs.',
         'desc': ['Lead a horse (or any work animal) to a horse crank and it walks in circles, turning the '
                  'shaft. The slow, steady power of the ancient world.'],
         'tasks': [{'item': 'createhorsepower:horse_crank'}]},
        {'key': 'casing', 'x': 10, 'y': 4, 'deps': ['horse_crank'],
         'title': 'Andesite Casing',
         'desc': ['Apply andesite alloy to a stripped log to make andesite casing: the body of the basic '
                  'machines.'],
         'tasks': [{'item': 'create:andesite_casing', 'count': 4}]},
        {'key': 'millstone', 'x': 12, 'y': 4, 'deps': ['casing'],
         'title': 'The Millstone', 'subtitle': 'A quern that never tires.',
         'desc': ['A millstone, built around a quern, grinds ores, minerals and dyes with a small bonus. '
                  '(Grain still goes on the hand quern: the millstone cannot tell fresh grain from rotten.)'],
         'tasks': [{'item': 'create:millstone'}]},
        {'key': 'water_wheel', 'x': 10, 'y': 6, 'deps': ['horse_crank', 'iron_anvil'],
         'title': 'The Water Wheel', 'guide_page': FG + 'mechanics/mechanical_power',
         'desc': ['Lumber and wrought iron rods make a water wheel. Set it in flowing water and it turns '
                  'forever. Choose your mill sites by rivers, as the Romans did.'],
         'tasks': [{'item': 'create:water_wheel'}]},
        {'key': 'press', 'x': 12, 'y': 6, 'deps': ['water_wheel', 'casing'],
         'title': 'The Mechanical Press',
         'desc': ['A press turns a double ingot into a sheet without the hammer: the anvil mechanised. '
                  'Put it above a depot or a belt.'],
         'tasks': [{'item': 'create:mechanical_press'}, {'item': 'create:depot'}]},
        {'key': 'basin', 'x': 14, 'y': 5, 'deps': ['press'], 'shape': 'heart', 'optional': True,
         'title': 'The Basin',
         'desc': ['A basin holds items and fluids for a mixer or press above it. Many recipes later on need '
                  'one.'],
         'tasks': [{'item': 'create:basin'}]},
        # --- Roads for travel --------------------------------------------------------------------
        {'key': 'via_romana', 'x': 4, 'y': 7, 'deps': ['aes.roads', 'iron_anvil'],
         'title': 'Via Romana', 'subtitle': 'Fast travel, earned.',
         'desc': ['Via Romana links signs along roads you have built: once two places are joined by a real '
                  'road, you can travel between them in an instant. Chart the road with a charting map.'],
         'tasks': [{'item': 'via_romana:charting_map|via_romana:charting_compass'}]},
        # --- Capstone ---------------------------------------------------------------------------------
        {'key': 'end', 'x': 14, 'y': 1, 'deps': ['iron_anvil', 'water_wheel', 'millstone'], 'shape': 'gear', 'size': 2.0,
         'title': 'The End of the Iron Age',
         'subtitle': 'Engineers wanted.',
         'desc': ['You have iron and machines turned by animals and water. Next: steel, the blast furnace, and Roman '
                  'engineering on a grand scale. Aqueducts, pumps, windmills and brass machines await in Ingenium.'],
         'tasks': [{'type': 'checkmark'}]},
    ],
}
