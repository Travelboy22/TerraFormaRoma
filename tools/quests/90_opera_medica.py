# TerraFormaRoma, by Travelboy22. Chapter: Firma Medica (group "opera"): Roman herbs and remedies.
# Replaces the Medicina row of 41_agricultura_side.py (side_willow_bark, side_salve, side_unguentarium, side_theriac).
FG = 'tfc:field_guide tfc:firmamedica/'
LC = 'patchouli:liber_coloni patchouli:province/farm'

CHAPTER = {
    'key': 'medica', 'order': 90, 'group': 'opera', 'icon': 'firmamedica:wound_salve',
    'title': 'Firma Medica', 'subtitle': 'Herbs, draughts, oils and salves of the Roman medicus.',
    'quests': [
        # --- Willow bark and the first draught (main line) -------------------------------------------
        {'key': 'start', 'x': 0, 'y': 0, 'deps': ['aes.quern'], 'shape': 'octagon', 'size': 1.5,
         'title': 'Medicina', 'subtitle': 'Travelboy22\'s Roman remedies.',
         'desc': ['Firma Medica adds herbs and remedies: draughts boiled in a pot, oils steeped in a barrel, '
                  'salves and poultices. Each works through a remedy effect; there are no potions or brewing.',
                  'It starts in the woods. Right-click a willow log with a knife: the log is stripped and drops '
                  'two willow bark. The Medicina category of the field guide has every recipe.'],
         'guide_page': [FG + 'medicus', LC],
         'tasks': [{'item': 'firmamedica:willow_bark', 'count': 4}]},
        {'key': 'grinding', 'x': 2, 'y': 0, 'deps': ['start'],
         'title': 'Ground Bark', 'guide_page': FG + 'preparing',
         'desc': ['Grind willow bark on the quern: each bark gives two ground willow bark. Dried herbs and the '
                  'resins are ground the same way.'],
         'tasks': [{'item': 'firmamedica:willow_bark_powder', 'count': 3}]},
        {'key': 'decoction', 'x': 4, 'y': 0, 'deps': ['grinding'],
         'title': 'Willow Decoction', 'subtitle': 'Against aches.', 'guide_page': FG + 'draughts',
         'desc': ['Boil three ground willow bark in a pot of water (1000 mB) to make willow decoction. Fill a jug '
                  'from the pot and drink it: Eased I for two minutes.',
                  'Eased cures Weakness, Slowness and Mining Fatigue, keeps them off, and cuts the damage you take '
                  'by 10% a level. The draughts quench thirst too. Tick this when you have drunk one.'],
         'tasks': [{'type': 'checkmark', 'icon': 'tfc:ceramic/jug'}]},
        {'key': 'poppy', 'x': 6, 'y': 0, 'deps': ['decoction', 'agricultura.wine'],
         'title': 'Poppy Draught', 'guide_page': FG + 'draughts',
         'desc': ['Dry TFC poppies on a drying mat and grind the heads on the quern. Two ground poppy and honey, '
                  'boiled in a pot of wine, make poppy draught: Eased II for four minutes, and a little tipsy.'],
         'tasks': [{'item': 'firmamedica:poppy_powder', 'count': 2}]},
        {'key': 'theriac', 'x': 8, 'y': 0, 'deps': ['poppy', 'resins'], 'shape': 'octagon',
         'title': 'Theriac', 'subtitle': 'The cure for everything.', 'guide_page': FG + 'draughts',
         'desc': ['The famous antidote of Roman physicians. Ground myrrh, ground frankincense, honey and oregano or '
                  'bay leaves, boiled in a pot of wine.',
                  'A jug of it gives Cleansed for five minutes, which cures Poison and Hunger and keeps them off, and '
                  'Mending for thirty seconds. Tick this when you have drunk one.'],
         'tasks': [{'item': 'firmamedica:myrrh_powder'}, {'item': 'firmamedica:frankincense_powder'},
                   {'type': 'checkmark', 'icon': 'tfc:ceramic/jug'}]},
        # --- Wild herbs (row above) ------------------------------------------------------------------
        {'key': 'herbs', 'x': 2, 'y': -2, 'deps': ['start'],
         'title': 'Mint and Lavender', 'subtitle': 'From the hortus and the hillside.', 'guide_page': FG + 'herbs',
         'desc': ['Two new wild plants. Wild mint likes cool to mild, moist ground (3 to 22 °C), even under trees; '
                  'wild lavender likes warm, dry, open ground (10 to 28 °C).',
                  'Pick one by hand for one to three sprigs. Cut it with a knife, scythe or hoe and the plant drops '
                  'too, to replant on dirt, grass or farmland. Fresh herbs rot like greens.'],
         'tasks': [{'item': 'firmamedica:mint|firmamedica:lavender', 'title': 'Mint or lavender', 'count': 3}]},
        {'key': 'dried', 'x': 4, 'y': -2, 'deps': ['herbs', 'agricultura.drying'],
         'title': 'Dried Herbs', 'guide_page': FG + 'preparing',
         'desc': ['Lay mint or lavender on a drying mat. Dried herbs keep far longer than fresh, and the quern '
                  'grinds each into two of its powder.'],
         'tasks': [{'item': 'firmamedica:dried_mint|firmamedica:dried_lavender', 'title': 'Dried mint or lavender'}]},
        {'key': 'tisane', 'x': 6, 'y': -2, 'deps': ['dried'],
         'title': 'Herbal Tisane', 'subtitle': 'For a clear head.', 'guide_page': FG + 'draughts',
         'desc': ['Three headache herbs in a pot of water: dried or ground mint and lavender, or Firmalife\'s bay '
                  'and basil leaves, in any mix. A jug of it gives Clear-headed for three minutes, which cures '
                  'Nausea, Blindness and Darkness. Tick this when you have drunk one.'],
         'tasks': [{'type': 'checkmark', 'icon': 'firmamedica:dried_mint'}]},
        # --- Wounds (row below) ----------------------------------------------------------------------
        {'key': 'poultice', 'x': 2, 'y': 2, 'deps': ['start'],
         'title': 'Herb Poultice', 'guide_page': FG + 'salves',
         'desc': ['Cloth (burlap, wool or silk), two wound herbs (TFC calendula or milfoil) and honey or sugar, '
                  'crafted together, make two poultices.',
                  'Hold use to bind one on yourself, or use it on another creature: it heals two hearts at once and '
                  'gives Mending II and Eased for thirty seconds. One use each.'],
         'tasks': [{'item': 'firmamedica:herb_poultice'}]},
        {'key': 'salve', 'x': 4, 'y': 2, 'deps': ['poultice', 'agricultura.olive_oil', 'agricultura.bees'],
         'title': 'Wound Salve', 'guide_page': FG + 'salves',
         'desc': ['In a pot: 250 mB of olive oil, beeswax, honey and two wound herbs. It makes two salves.',
                  'Each salve has four uses. A use heals one heart at once and gives Mending for a minute: half a '
                  'heart every three seconds. It works on horses and dogs as well.'],
         'tasks': [{'item': 'firmamedica:wound_salve'}]},
        # --- Oils and resins (bottom rows) -----------------------------------------------------------
        {'key': 'unguentarium', 'x': 2, 'y': 4, 'deps': ['start'],
         'title': 'The Unguentarium', 'subtitle': 'A little flask for oils.', 'guide_page': FG + 'oils',
         'desc': ['Knap clay into an unfired unguentarium and fire it in a pit kiln. It holds 100 mB of oil, four '
                  'doses, and only takes the healing oils. Here are a few resins for the oils and theriac ahead.'],
         'tasks': [{'item': 'firmamedica:unguentarium'}]},
        {'key': 'lavender_oil', 'x': 4, 'y': 4, 'deps': ['unguentarium', 'dried', 'agricultura.olive_oil'],
         'title': 'Lavender Oil', 'guide_page': FG + 'oils',
         'desc': ['Seal 250 mB of olive oil and one ground lavender in a barrel for eight hours. Fill the '
                  'unguentarium from the barrel (right-click it, or use the barrel\'s container slot).',
                  'Hold use to anoint yourself, or use it on another creature: Clear-headed for three minutes and '
                  'half a heart. Tick this when you have anointed someone.'],
         'tasks': [{'item': 'firmamedica:lavender_powder'}, {'type': 'checkmark', 'icon': 'firmamedica:unguentarium'}]},
        {'key': 'resins', 'x': 4, 'y': 6, 'deps': ['unguentarium'],
         'title': 'Myrrh and Frankincense', 'subtitle': 'Tears of the warm lands.', 'guide_page': FG + 'herbs',
         'desc': ['Right-click an acacia log with a knife for myrrh, or a kapok log for frankincense. The log is '
                  'stripped, and where the yearly average temperature is 15 °C or more, it drops a resin about one '
                  'time in three. Old chests sometimes hold them too.',
                  'Grind them on the quern for ground myrrh and ground frankincense.'],
         'tasks': [{'item': 'firmamedica:myrrh|firmamedica:frankincense', 'title': 'Myrrh or frankincense',
                    'count': 2}]},
        {'key': 'myrrh_oil', 'x': 6, 'y': 4, 'deps': ['lavender_oil', 'resins'],
         'title': 'Myrrh Oil', 'guide_page': FG + 'oils',
         'desc': ['Seal 250 mB of olive oil and one ground myrrh or ground frankincense in a barrel for eight hours. '
                  'A dose from the unguentarium heals one heart and gives Mending for 45 seconds and Cleansed for '
                  'thirty. Tick this when you have anointed someone with it.'],
         'tasks': [{'item': 'firmamedica:myrrh_powder|firmamedica:frankincense_powder', 'title': 'Ground myrrh or frankincense'},
                   {'type': 'checkmark', 'icon': 'firmamedica:unguentarium'}]},
    ],
}
