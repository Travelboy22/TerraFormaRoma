# TerraFormaRoma, by Travelboy22. Chapter: Popina (Caupona: Roman kitchen, food and baths), group "province".
STOVES = ('caupona:mud_kitchen_stove|caupona:brick_kitchen_stove|caupona:stone_brick_kitchen_stove|'
          'caupona:opus_incertum_kitchen_stove|caupona:opus_latericium_kitchen_stove')
COUNTERS = ('caupona:mud_counter_with_dolium|caupona:brick_counter_with_dolium|caupona:stone_brick_counter_with_dolium|'
            'caupona:opus_incertum_counter_with_dolium|caupona:opus_latericium_counter_with_dolium')
FIREBOXES = ('caupona:brick_hypocaust_firebox|caupona:stone_brick_hypocaust_firebox|'
             'caupona:opus_incertum_hypocaust_firebox|caupona:opus_latericium_hypocaust_firebox')
PANS = 'caupona:copper_frying_pan|caupona:iron_frying_pan|caupona:lead_frying_pan'
ASPICS = ('caupona:goulash_aspic|caupona:fish_soup_aspic|caupona:meat_soup_aspic|caupona:vegetable_soup_aspic|'
          'caupona:poultry_soup_aspic|caupona:hodgepodge_aspic|caupona:borscht_aspic|caupona:egg_drop_soup_aspic|'
          'caupona:mushroom_soup_aspic|caupona:pumpkin_soup_aspic|caupona:nettle_soup_aspic|caupona:stock_aspic')
STEWS = ('caupona:goulash|caupona:fish_soup|caupona:meat_soup|caupona:vegetable_soup|caupona:poultry_soup|'
         'caupona:hodgepodge|caupona:borscht|caupona:egg_drop_soup|caupona:mushroom_soup|caupona:pumpkin_soup|'
         'caupona:nettle_soup|caupona:porridge|caupona:congee|caupona:gruel|caupona:fish_chowder|caupona:vegetable_chowder')
COLUMNS = ('caupona:stone_column_shaft|caupona:stone_column_fluted_shaft|caupona:stone_ionic_column_capital|'
           'caupona:stone_tuscan_column_capital|caupona:stone_acanthine_column_capital|caupona:felsic_tuff_column_shaft|caupona:calcite_column_shaft|caupona:felsic_tuff_column_fluted_shaft|'
           'caupona:calcite_column_fluted_shaft|caupona:felsic_tuff_ionic_column_capital|caupona:calcite_ionic_column_capital')

CHAPTER = {
    'key': 'popina', 'order': 45, 'group': 'province', 'icon': 'caupona:stew_pot',
    'layout': 'auto',  # x/y computed by quest_layout.py
    'title': 'Popina',
    'subtitle': 'The Roman kitchen: stoves, stew pots, aspics, frying pans and the hypocaust bath (Caupona).',
    'quests': [
        {'key': 'start', 'x': 0, 'y': 0, 'deps': ['aes.bronze_anvil'], 'shape': 'octagon', 'size': 1.5,
         'title': 'A Roman Kitchen',
         'desc': ['Caupona brings the kitchens of Pompeii: a stove that holds heat, a stew pot that simmers whatever '
                  'you put in it, and counters with buried dolia (jars) for fermenting and storing.',
                  'Its handbook (the Vade Mecum for Innkeepers) explains every recipe. TFC meat, fish, vegetables and '
                  'grain all work as ingredients.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'stove', 'x': 2, 'y': -1, 'deps': ['start'],
         'title': 'The Kitchen Stove', 'desc': ['Fuel it with wood or charcoal; the stove keeps the pot hot.'],
         'tasks': [{'item': STOVES}]},
        {'key': 'stew_pot', 'x': 4, 'y': -1, 'deps': ['stove'],
         'title': 'The Stew Pot', 'desc': ['Fill it with water or stock, add ingredients and let it simmer. '
                                           'What comes out depends on what goes in.'],
         'tasks': [{'item': 'caupona:stew_pot|caupona:lead_stew_pot'}]},
        {'key': 'first_stew', 'x': 6, 'y': -1, 'deps': ['stew_pot'],
         'title': 'Prandium', 'subtitle': 'Lunch, Roman style.',
         'desc': ['Cook a proper stew or porridge. Ladle it out with a wooden bowl (three lumber and glue): '
                  'the pot does not take TFC\'s ceramic bowl. Hot food rots fast in TFC: eat it or preserve it.'],
         'tasks': [{'item': STEWS}]},
        {'key': 'aspic', 'x': 8, 'y': -1, 'deps': ['first_stew'], 'shape': 'octagon',
         'title': 'Aspic', 'subtitle': 'Food that keeps.',
         'desc': ['Pour a stew made on stock into a counter with dolium and leave it half a day: it sets into an aspic. '
                  'Roman cooks preserved meat and fish this way. In TerraFormaRoma aspics rot six times slower than '
                  'soups.'],
         'tasks': [{'item': ASPICS}]},
        {'key': 'pan', 'x': 4, 'y': 1, 'deps': ['stove'],
         'title': 'The Frying Pan', 'desc': ['Sauté meat, fish, greens and roots on the stove.'],
         'tasks': [{'item': PANS}]},
        {'key': 'dolium', 'x': 2, 'y': 1, 'deps': ['start'],
         'title': 'Dolium', 'desc': ['A counter with a buried jar ferments and mixes: garum, vinegar, dough...'],
         'tasks': [{'item': COUNTERS}]},
        {'key': 'loaf', 'x': 6, 'y': 1, 'deps': ['dolium', 'pan'], 'any_dep': True, 'shape': 'heart', 'optional': True,
         'title': 'Bread Bowls', 'desc': ['Serve a stew in a loaf: more filling, and it travels better.'],
         'tasks': [{'item': 'caupona:loaf'}]},
        {'key': 'stonecutter', 'x': 2, 'y': 3, 'deps': ['start', 'ferrum.iron_anvil'], 'shape': 'heart', 'optional': True,
         'title': 'Columns and Capitals', 'subtitle': 'Tuscan, Ionic, Corinthian.',
         'desc': ['A stonecutter (wrought iron sheet over smooth stone) cuts stone into column shafts, fluted '
                  'shafts and capitals. Build a temple, or at least a nice porch.'],
         'tasks': [{'item': 'minecraft:stonecutter'}, {'item': COLUMNS, 'title': 'Column parts', 'count': 4}]},
        {'key': 'mosaic', 'x': 4, 'y': 3, 'deps': ['stonecutter'], 'shape': 'heart', 'optional': True,
         'title': 'Mosaic', 'desc': ['Tesserae on a tessellation workbench make mosaic floors.'],
         'tasks': [{'item': 'caupona:tessellation_workbench'}, {'item': 'caupona:mosaic', 'count': 8}]},
        {'key': 'hypocaust', 'x': 8, 'y': 1, 'deps': ['aspic', 'ingenium.start'], 'any_dep': True, 'shape': 'octagon',
         'title': 'Thermae', 'subtitle': 'The hypocaust bath.',
         'desc': ['Set a firebox on a lit stove and lay caliducts level with it. Water above the caliducts becomes a '
                  'warm bath. Bathing warms you through and is very Roman. Build one for the cold months.'],
         'tasks': [{'item': FIREBOXES}, {'item': 'caupona:brick_caliduct', 'count': 8}]},
        {'key': 'end', 'x': 10, 'y': 0, 'deps': ['aspic', 'hypocaust'], 'shape': 'gear', 'size': 2.0,
         'title': 'Caupona', 'subtitle': 'An inn of your own.',
         'desc': ['Hot food, preserved food and a warm bath: travellers on your roads will thank you.'],
         'tasks': [{'type': 'checkmark'}]},
    ],
}
