# TerraFormaRoma, by Travelboy22. Chapter: Aes (Bronze Age), group "ages".
FG = 'tfc:field_guide tfc:'
BRONZES = 'tfc:metal/ingot/bronze|tfc:metal/ingot/bismuth_bronze|tfc:metal/ingot/black_bronze'
BRONZE_ANVILS = 'tfc:metal/anvil/bronze|tfc:metal/anvil/bismuth_bronze|tfc:metal/anvil/black_bronze'

CHAPTER = {
    'key': 'aes', 'order': 20, 'group': 'ages', 'icon': 'tfc:metal/anvil/bronze',
    'layout': 'auto',  # x/y computed by quest_layout.py
    'title': 'Aes',
    'subtitle': 'The Bronze Age: alloys, the first tools that last, carts, roads and bread.',
    'quests': [
        {'key': 'start', 'x': 0, 'y': 0, 'deps': ['lapidea.copper_anvil'], 'shape': 'octagon', 'size': 1.5,
         'title': 'Working Metal', 'guide_page': FG + 'metalworking/anvils',
         'subtitle': 'Hit it until it is right.',
         'desc': ['Your copper anvil shapes hot metal: a chain of hits, draws and punches, ending in the right last '
                  'moves. Sheets, rods and tool heads all start here.',
                  'Every anvil recipe needs a hammer in your inventory.'],
         'tasks': [{'item': '#c:tools/hammer|tfc:metal/hammer/copper'}]},
        # --- Finding the alloy metals ------------------------------------------------------------
        {'key': 'propick', 'x': 2, 'y': -1, 'deps': ['start'],
         'title': 'The Prospector\'s Pick', 'guide_page': FG + 'metalworking/prospecting',
         'desc': ['Right-click stone with a prospector\'s pick to survey the ground straight below it, all the way '
                  'to bedrock: every ore in the column, with its depth and grade. A copper pick surveys a single '
                  'column, bronze 3x3, wrought iron 5x5, steel 7x7, black steel 9x9, red or blue steel 11x11. Sneak '
                  'and right-click for TerraFirmaCraft\'s own scan of the area around you.',
                  'Copper alone is soft: alloy it with tin for bronze.'],
         'tasks': [{'item': '#c:tools/propick|tfc:metal/propick/copper|tfc:metal/propick/bronze|'
                            'tfc:metal/propick/bismuth_bronze|tfc:metal/propick/black_bronze'}]},
        {'key': 'survey', 'x': 2, 'y': -3, 'deps': ['propick'], 'shape': 'heart', 'optional': True,
         'title': 'Surveying Down', 'guide_page': 'patchouli:liber_coloni patchouli:changes/prospecting',
         'subtitle': 'Everything below your feet.',
         'desc': ['In this pack the pick looks straight down: right-click the ground and you get every ore between '
                  'that block and bedrock, how many blocks, at what depth and of what grade. A bronze pick surveys '
                  'a 3x3 column. Dig where the list says rich.',
                  'Tick this when your first survey finds something worth mining.'],
         'tasks': [{'type': 'checkmark', 'icon': 'tfc:metal/propick/bronze'}]},
        {'key': 'tin', 'x': 4, 'y': -2, 'deps': ['propick'], 'any_dep': True,
         'title': 'Cassiterite', 'subtitle': 'Tin, for classic bronze.',
         'desc': ['Cassiterite is tin ore. Survey with your prospector\'s pick, dig down to it, and melt it '
                  'with copper for bronze. Mining raw stone can bring the roof down: place supports as you go.'],
         'tasks': [{'item': 'tfc:ore/small_cassiterite|tfc:ore/poor_cassiterite|tfc:ore/normal_cassiterite|'
                            'tfc:ore/rich_cassiterite', 'count': 8}]},
        {'key': 'other_alloys', 'x': 4, 'y': 0, 'deps': ['propick'], 'shape': 'heart', 'optional': True,
         'title': 'Bismuth and Zinc',
         'desc': ['Bismuthinite gives bismuth and sphalerite gives zinc. Bismuth and zinc together with copper make '
                  'bismuth bronze; zinc alone with copper makes brass, which becomes important when the machines '
                  'arrive.'],
         'tasks': [{'item': '|'.join(f'tfc:ore/{g}_{o}' for o in ('bismuthinite', 'sphalerite') for g in ('small', 'poor', 'normal', 'rich')), 'title': 'Bismuthinite or sphalerite', 'count': 4}]},
        {'key': 'alloy', 'x': 6, 'y': -1, 'deps': ['tin', 'other_alloys'], 'any_dep': True,
         'title': 'Bronze', 'guide_page': FG + 'getting_started/primitive_alloys',
         'subtitle': 'Mix in the vessel.',
         'desc': ['Melt copper and tin together in a vessel in the right ratio (88 to 92 percent copper). '
                  'The vessel shows what alloy you have.'],
         'tasks': [{'item': BRONZES, 'count': 4}]},
        {'key': 'bronze_anvil', 'x': 8, 'y': -1, 'deps': ['alloy'], 'shape': 'gear', 'size': 2.0,
         'title': 'The Bronze Anvil',
         'subtitle': 'Tier II.',
         'desc': ['Weld fourteen bronze ingots into seven double ingots and craft them into a bronze anvil, as you did the copper one. '
                  'Bronze tools last far longer than copper, and the anvil unlocks the next tier of recipes.'],
         'tasks': [{'item': BRONZE_ANVILS}]},
        {'key': 'bronze_tools', 'x': 8, 'y': 1, 'deps': ['alloy'],
         'title': 'Bronze Tools',
         'desc': ['A bronze pickaxe mines the hard rock where the best ores hide.'],
         'tasks': [{'item': 'tfc:metal/pickaxe/bronze|tfc:metal/pickaxe/bismuth_bronze|tfc:metal/pickaxe/black_bronze'}]},
        # --- Mining -----------------------------------------------------------------------------------
        {'key': 'supports', 'x': 10, 'y': 1, 'deps': ['bronze_tools'], 'shape': 'circle',
         'title': 'Mechanic: Collapses', 'guide_page': FG + 'mechanics/advanced_building_materials',
         'desc': ['Mining raw stone can bring the ceiling down on your head. Wooden supports stop collapses '
                  'within a few blocks. The support indicator shows their range.'],
         'tasks': [{'item': '#tfc:support_beams|tfc:wood/support/oak', 'count': 8}]},
        {'key': 'chisel', 'x': 10, 'y': 3, 'deps': ['bronze_tools'], 'shape': 'heart', 'optional': True,
         'title': 'The Chisel', 'guide_page': FG + 'metalworking/chisel',
         'desc': ['A chisel and hammer turn rough stone into smooth stone, stairs and slabs: the first step '
                  'towards Roman masonry.'],
         'tasks': [{'item': '#c:tools/chisel'}]},
        # --- Grain and bread -----------------------------------------------------------------------
        {'key': 'grain', 'x': 0, 'y': 3, 'deps': ['start'],
         'title': 'Grain', 'guide_page': FG + 'food/crops',
         'desc': ['Wild crops grow in every climate. Take the seeds, till a field near water and plant them. Wheat, '
                  'barley, oats, rye, rice or maize: grain is the basis of a civilisation.',
                  'Cut the harvested crop with a knife in the crafting grid to get grain and straw.'],
         'tasks': [{'item': '#c:foods/grain', 'count': 8}]},
        {'key': 'quern', 'x': 2, 'y': 3, 'deps': ['grain'],
         'title': 'The Quern', 'subtitle': 'Grind your grain.',
         'desc': ['A quern and handstone grind grain into flour. The quern needs three smooth stone: chisel raw stone '
                  'with a chisel and hammer. Later a horse, then a water wheel, will turn the millstone for you.'],
         'tasks': [{'item': 'tfc:quern'}, {'item': 'tfc:handstone'}]},
        {'key': 'bread', 'x': 4, 'y': 3, 'deps': ['quern'],
         'title': 'Daily Bread', 'guide_page': FG + 'food/bread',
         'desc': ['Flour and water make dough, dough baked over a fire makes bread. Grain keeps longest of all: bake '
                  'bread when you need it.'],
         'tasks': [{'item': '#c:foods/bread'}]},
        # --- Barrels and preservation -------------------------------------------------------------
        {'key': 'barrel', 'x': 4, 'y': 5, 'deps': ['quern'],
         'title': 'The Barrel', 'subtitle': 'The workhorse of the kitchen.',
         'desc': ['Barrels hold fluids and process items: soak hides, make brine and limewater, pickle '
                  'vegetables, and brew beer and cider.'],
         'tasks': [{'item': '#tfc:barrels|tfc:wood/barrel/oak'}]},
        {'key': 'salt', 'x': 6, 'y': 5, 'deps': ['barrel'],
         'title': 'Salt and Brine', 'guide_page': FG + 'food/decay',
         'desc': ['Grind halite (rock salt) in a quern to get salt. Salted, brined and smoked food lasts many times '
                  'longer: the start of a proper larder.'],
         'tasks': [{'item': 'tfc:powder/salt', 'count': 4}]},
        {'key': 'beer', 'x': 6, 'y': 7, 'deps': ['barrel'], 'shape': 'heart', 'optional': True,
         'title': 'The First Brew',
         'desc': ['Barley flour and water, sealed in a barrel for a few days, make beer; apples make cider. You need a '
                  'bucket to fill the barrel with water. Left to age, drinks get better: see the Agricultura chapter.'],
         'tasks': [{'item': 'tfc:wooden_bucket'}]},
        # --- Carts and roads ------------------------------------------------------------------------
        {'key': 'wheels', 'x': 8, 'y': 3, 'deps': ['bronze_anvil'],
         'title': 'Wheels',
         'desc': ['Eight sticks around a plank make a cart wheel. Planks, two chests and two wheels make a supply cart.'],
         'tasks': [{'item': '#tfcastikorcarts:cart_wheel', 'title': 'Cart wheels', 'count': 2}]},
        {'key': 'supply_cart', 'x': 10, 'y': 5, 'deps': ['wheels'],
         'title': 'The Supply Cart', 'subtitle': 'Logistics, the Roman way.',
         'desc': ['Hitch a supply cart to a horse (or pull it yourself) to carry goods. This is the first step of the '
                  'long road to the Horreum.'],
         'tasks': [{'item': '#tfcastikorcarts:supply_cart', 'title': 'Any supply cart'}]},
        {'key': 'plow', 'x': 10, 'y': 7, 'deps': ['wheels'], 'shape': 'heart', 'optional': True,
         'title': 'The Plough',
         'desc': ['A horse-drawn plough tills whole strips of field at once. Big farms start here.'],
         'tasks': [{'item': '#tfcastikorcarts:plow', 'title': 'Any plough'}]},
        {'key': 'roads', 'x': 12, 'y': 5, 'deps': ['supply_cart'],
         'title': 'Viae', 'subtitle': 'All roads lead to Rome.',
         'desc': ['Roads and Roofs lets you build proper roads. Forge a mattock and use it to tamp the soil. Spread '
                  'crushed base course (gravel, a loose rock and a hammer) on it, then lay loose rocks, flagstones or '
                  'bricks on top. Roads make you and your carts faster.',
                  'In the Iron Age, Via Romana lets you travel instantly along roads you have built.'],
         'tasks': [{'item': '#rnr:base_course', 'count': 16},
                   {'item': '#rnr:cobble_road_items|#rnr:flagstone_road_items|#rnr:sett_road_items', 'count': 16}]},
        {'key': 'roof', 'x': 12, 'y': 7, 'deps': ['roads'], 'shape': 'heart', 'optional': True,
         'title': 'A Tiled Roof',
         'desc': ['Fire unfired roof tiles, then use them on roof framing to make a tiled roof: no more thatch catching '
                  'fire.'],
         'tasks': [{'item': 'rnr:ceramic_roof_tile', 'count': 16}]},
        # --- Capstone -------------------------------------------------------------------------------
        {'key': 'end', 'x': 12, 'y': 1, 'deps': ['bronze_anvil', 'supply_cart', 'bread'], 'shape': 'gear', 'size': 2.0,
         'title': 'The End of the Bronze Age',
         'subtitle': 'Iron calls.',
         'desc': ['You can work metal, feed yourself and move goods. Iron is next: it needs a bloomery, '
                  'a bigger fire and much more charcoal. The Ferrum chapter is open.'],
         'tasks': [{'type': 'checkmark'}]},
    ],
}
