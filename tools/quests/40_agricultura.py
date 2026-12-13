# TerraFormaRoma, by Travelboy22. Chapter: Agricultura (side chapter, group "province").
# Farming, husbandry, preserved food, cheese, wine and aged drinks. Gated by the same anvils as the ages.
FG = 'tfc:field_guide tfc:'
CHEESES = ('firmalife:food/gouda|firmalife:food/cheddar|firmalife:food/chevre|firmalife:food/feta|'
           'firmalife:food/rajya_metok|firmalife:food/shosha|firmalife:food/blue_cheese|firmalife:food/mozzarella')
OVENS = 'firmalife:clay_oven_bottom|firmalife:brick_oven_bottom|firmalife:insulated_brick_oven_bottom'
WINES = ('firmalife:bucket/red_wine|firmalife:bucket/white_wine|firmalife:bucket/rose_wine|'
         'firmalife:bucket/sparkling_wine|firmalife:bucket/dessert_wine|firmalife:olivine_wine_bottle|'
         'firmalife:hematitic_wine_bottle|firmalife:volcanic_wine_bottle')
AGED = ('tfcagedalcohol:bucket/aged_beer|tfcagedalcohol:bucket/aged_cider|tfcagedalcohol:bucket/aged_mead|'
        'tfcagedalcohol:bucket/aged_rum|tfcagedalcohol:bucket/aged_sake|tfcagedalcohol:bucket/aged_vodka|'
        'tfcagedalcohol:bucket/aged_whiskey|tfcagedalcohol:bucket/aged_rye_whiskey|tfcagedalcohol:bucket/aged_corn_whiskey')

CHAPTER = {
    'key': 'agricultura', 'order': 40, 'group': 'province', 'icon': 'firmalife:food/gouda',
    'layout': 'auto',  # x/y computed by quest_layout.py
    'title': 'Agricultura',
    'subtitle': 'Fields, herds, cellars and vineyards: the real wealth of a province.',
    'quests': [
        # --- Fields ----------------------------------------------------------------------------
        {'key': 'start', 'x': 0, 'y': 0, 'deps': ['aes.grain'], 'shape': 'octagon', 'size': 1.5,
         'title': 'Mechanic: Farmland', 'guide_page': FG + 'food/farmland',
         'desc': ['Each crop draws on one of three soil nutrients and grows only in its temperature and '
                  'hydration range. Rotate crops and fertilise to keep your fields rich.',
                  'This chapter runs alongside the ages: each part opens with the anvil it needs.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'compost', 'x': 2, 'y': -1, 'deps': ['start'],
         'title': 'Compost', 'guide_page': FG + 'food/composter',
         'desc': ['A composter turns plant waste and rotten food into compost: the Roman farmer wasted '
                  'nothing.'],
         'tasks': [{'item': 'tfc:composter'}]},
        {'key': 'fertiliser', 'x': 4, 'y': -1, 'deps': ['compost'], 'shape': 'heart', 'optional': True,
         'title': 'Fertilisers', 'guide_page': FG + 'food/fertilizers',
         'desc': ['Saltpeter, wood ash, bone meal and guano each restore a nutrient. Keep some of each.'],
         'tasks': [{'item': 'tfc:powder/saltpeter|tfc:powder/wood_ash|minecraft:bone_meal|tfc:groundcover/guano'}]},
        # --- Husbandry ----------------------------------------------------------------------------
        {'key': 'husbandry', 'x': 2, 'y': 1, 'deps': ['start'], 'shape': 'circle',
         'title': 'Mechanic: Animal Husbandry', 'guide_page': FG + 'food/animal_husbandry',
         'desc': ['Wild animals can be tamed with the food they like. Familiar animals give more milk, '
                  'wool and eggs, and breed. Treat them well: they remember.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'eggs', 'x': 4, 'y': 1, 'deps': ['husbandry'],
         'title': 'Chickens', 'tasks': [{'item': 'minecraft:egg', 'count': 6}]},
        {'key': 'wool', 'x': 4, 'y': 3, 'deps': ['husbandry'],
         'title': 'Sheep and Wool',
         'desc': ['Wool comes from shearing animals: sheep in dry lands, alpacas in cool, wet ones, musk oxen in '
                  'the cold. Tame one first and let it grow up and get to know you; then use shears on it. A sheared '
                  'animal grows its fleece back after a few days.',
                  'Spin the wool into yarn on a spindle and weave the yarn into cloth on a loom. Warm clothing '
                  'keeps you alive through winter.'],
         'tasks': [{'item': 'tfc:wool'}, {'item': 'tfc:wool_yarn', 'count': 8}, {'item': 'tfc:wool_cloth'}]},
        {'key': 'leather', 'x': 6, 'y': 3, 'deps': ['wool'], 'shape': 'heart', 'optional': True,
         'title': 'Leather', 'desc': ['Soak hides in limewater, scrape them on a log, soak them in water, then tan them in tannin.'],
         'tasks': [{'item': 'minecraft:leather', 'count': 4}]},
        {'key': 'milk', 'x': 6, 'y': 1, 'deps': ['eggs', 'husbandry'], 'any_dep': True,
         'title': 'Milk', 'desc': ['Cows, goats and yaks give milk. Seal two buckets of milk with one rennet in a barrel: in a few hours '
                                   'it curdles. Rennet comes from cows, goats, sheep, yaks and musk oxen. Tick this off when you have a '
                                   'bucket of curdled milk.'],
         'tasks': [{'type': 'checkmark', 'icon': 'tfc:wooden_bucket'}]},
        # --- The kitchen and cellar (Firmalife) ------------------------------------------------------
        {'key': 'oven', 'x': 2, 'y': 5, 'deps': ['aes.bronze_anvil'],
         'title': 'The Oven', 'subtitle': 'Firmalife kitchens.',
         'desc': ['A clay or brick oven bakes bread, pizza and pies in batches, and roasts far better than a '
                  'firepit. Build the bottom, top and chimney.'],
         'tasks': [{'item': OVENS}]},
        {'key': 'mixing_bowl', 'x': 4, 'y': 5, 'deps': ['oven'],
         'title': 'The Mixing Bowl', 'tasks': [{'item': 'firmalife:mixing_bowl'}]},
        {'key': 'drying', 'x': 4, 'y': 7, 'deps': ['oven'],
         'title': 'Drying Mats',
         'desc': ['Fruit and herbs dry in the sun on a drying mat. Dried food keeps for months.'],
         'tasks': [{'item': 'firmalife:drying_mat', 'count': 4}]},
        {'key': 'jars', 'x': 6, 'y': 7, 'deps': ['drying'],
         'title': 'Preserves', 'guide_page': FG + 'food/jarring',
         'desc': ['Fruit cooked with sugar and sealed in jars becomes jam that never rots. A good larder '
                  'is one full of jars.'],
         'tasks': [{'item': '#tfc:foods/sealed_preserves', 'title': 'Sealed jars', 'count': 3}]},
        {'key': 'cellar', 'x': 8, 'y': 3, 'deps': ['milk', 'ferrum.start'],
         'title': 'The Cellar', 'subtitle': 'Cool and dark.',
         'desc': ['Wall a room in sealed bricks with a sealed brick door. Put a climate station on the floor against a '
                  'wall. Cooler places keep food better; cheese ripens there.'],
         'tasks': [{'item': 'firmalife:sealed_bricks', 'count': 32}]},
        {'key': 'cheese', 'x': 10, 'y': 3, 'deps': ['cellar'], 'shape': 'octagon',
         'title': 'Cheese', 'subtitle': 'Patience, in wheels.',
         'desc': ['Seal curdled milk with cheesecloth to get curds. Craft curds into a cheddar wheel, or seal them in '
                  'salt water for gouda. Age the wheel in a cellar and slice it with a knife. The Imperial Charter will '
                  'ask for one.'],
         'tasks': [{'item': 'firmalife:cheesecloth'}, {'item': CHEESES}]},
        # --- Bees, grapes and wine ------------------------------------------------------------------
        {'key': 'bees', 'x': 8, 'y': 7, 'deps': ['jars'], 'shape': 'heart', 'optional': True,
         'title': 'Bees', 'desc': ['A beehive with frames gives honey and beeswax, and helps your crops.'],
         'tasks': [{'item': 'firmalife:beehive'}, {'item': 'firmalife:jar/honey'}]},
        {'key': 'greenhouse', 'x': 8, 'y': 5, 'deps': ['cellar'],
         'title': 'The Greenhouse', 'subtitle': 'Summer all year.',
         'desc': ['Greenhouse walls and roof around a climate station grow crops and fruit out of season. '
                  'Grapes, figs and olives that would never survive your climate thrive inside.'],
         'tasks': [{'item': 'firmalife:climate_station'}, {'item': '#firmalife:greenhouse/copper|#firmalife:greenhouse/iron|'
                                                                     '#firmalife:greenhouse/treated_wood', 'count': 16}]},
        {'key': 'grapes', 'x': 10, 'y': 5, 'deps': ['greenhouse'],
         'title': 'Vineyard', 'desc': ['Grapes grow on trellises. Stomp them in a stomping barrel, seal them in a barrel of water for five '
                                       'days, then press them in a barrel press: wine, the drink of Rome.'],
         'tasks': [{'item': '#firmalife:stomping_barrels', 'title': 'Stomping barrel'}, {'item': 'firmalife:jar/red_grapes|firmalife:jar/white_grapes|'
                                                       'firmalife:food/red_grapes|firmalife:food/white_grapes'}]},
        {'key': 'wine', 'x': 12, 'y': 5, 'deps': ['grapes'], 'shape': 'octagon',
         'title': 'Vinum',
         'desc': ['Corked wine ages in its bottle; a wine shelf stores and shows the bottles. The Governor will want to '
                  'taste it.'],
         'tasks': [{'item': WINES}]},
        {'key': 'aged', 'x': 12, 'y': 7, 'deps': ['wine', 'aes.beer'], 'any_dep': True,
         'title': 'Aged Drinks', 'subtitle': 'Time is an ingredient.',
         'desc': ['Beer, cider, mead and spirits left sealed in a barrel for months become aged drinks, with better '
                  'effects and value. Fill the barrel to the top (ten buckets) before sealing it. Tick this off when '
                  'your first aged drink is ready.'],
         'tasks': [{'type': 'checkmark', 'icon': 'tfc:wooden_bucket'}]},
        {'key': 'olive_oil', 'x': 12, 'y': 3, 'deps': ['cheese'], 'shape': 'heart', 'optional': True,
         'title': 'Olive Oil', 'desc': ['Grind olives into paste. Boil five paste in a pot of water, pour it into a barrel and add a jute net '
                                        'to skim off the oil: lamp fuel, cooking fat and a trade good. Tick this off when you have a bucket '
                                        'of olive oil. In Ingenium a heated mixer does the boiling for you.'],
         'tasks': [{'type': 'checkmark', 'icon': 'tfc:wooden_bucket'}]},
        {'key': 'end', 'x': 14, 'y': 5, 'deps': ['cheese', 'wine', 'jars'], 'shape': 'gear', 'size': 2.0,
         'title': 'A Full Larder',
         'desc': ['Cheese, wine and preserves: your province can feed itself through any winter. The '
                  'Horreum will one day hold all of it.'],
         'tasks': [{'type': 'checkmark'}]},
    ],
}
