# TerraFormaRoma, by Travelboy22. Chapter: Infernum (the Nether), group "province".
# The Nether in this pack is vanilla's Nether dimension (minecraft:the_nether) reworked by the Beneath mod in
# TFC's style; Beneath's own guide calls it "the Beneath". This chapter gets the player there (volcanic
# obsidian and a steel pick, or Beneath's sacrifice), keeps them alive (water, light, knapped tools) and walks
# through what only the Nether has: cursecoal and the Hellforge, soul farming, altars, lost pages and tomes.
# Ghost peppers are left out: they have no source in a TFC world (hidden in EMI, see terraforma_hidden.js).
GUIDE = 'patchouli:liber_coloni patchouli:'
FG = 'tfc:field_guide tfc:'
BN = FG + 'beneath/'

CHAPTER = {
    'key': 'infernum', 'order': 48, 'group': 'province', 'icon': 'beneath:hellbricks',
    'layout': 'auto',  # x/y computed by quest_layout.py
    'title': 'Infernum',
    'subtitle': 'The Nether, or "the Beneath": the underworld below the province.',
    'quests': [
        {'key': 'start', 'deps': ['aes.start'], 'shape': 'octagon', 'size': 1.5,
         'title': 'Infernum', 'subtitle': 'Facilis descensus Averno.', 'guide_page': BN + 'beneath',
         'desc': ['Below the province lies the underworld. In the game it is called the Nether: vanilla\'s '
                  'Nether dimension, with its five biomes and their usual names (Nether Wastes, Soul Sand Valley, '
                  'Crimson Forest, Warped Forest, Basalt Deltas).',
                  'The Beneath mod rebuilds it in TerraFirmaCraft\'s style, and its pages in the TFC field guide '
                  'call it "the Beneath". Both names mean the same place.',
                  'Trees grow there, rocks lie on the ground, ores form in veins and stone caves in. There is no '
                  'vanilla shortcut: you must work harder to survive.'],
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:netherrack'}]},
        # --- The way down -----------------------------------------------------------------------------
        {'key': 'obsidian', 'deps': ['start'],
         'title': 'Volcanic Glass',
         'desc': ['Obsidian forms inside TFC\'s volcanoes (shield volcanoes, stratovolcanoes, cinder cones and '
                  'tuyas), in their basalt, andesite, dacite and rhyolite, thickest around old vents. Obsidian '
                  'shards on the surface show you are on one.',
                  'Only a steel pickaxe or better breaks it and keeps it. Without one, cast it where it '
                  'stands: pour water on still lava, block by block, in the shape of the frame.'],
         'tasks': [{'item': 'minecraft:obsidian', 'count': 10}]},
        {'key': 'flint_and_steel', 'deps': ['start'],
         'title': 'Flint and Steel',
         'desc': ['A flint and a steel rod make a flint and steel to light the portal.'],
         'tasks': [{'item': 'minecraft:flint_and_steel'}]},
        {'key': 'portal', 'deps': ['obsidian', 'flint_and_steel'], 'shape': 'octagon',
         'title': 'The Gate', 'guide_page': GUIDE + 'changes/rules',
         'desc': ['Build an obsidian frame four wide and five tall (the corners may be left out), light the inside '
                  'with flint and steel and step through.',
                  'Mark where the portal stands: the way back is the only easy one.'],
         'tasks': [{'type': 'dimension', 'dimension': 'minecraft:the_nether', 'icon': 'minecraft:obsidian'}]},
        {'key': 'sacrifice', 'deps': ['start'], 'shape': 'heart', 'optional': True,
         'title': 'The Old Way', 'guide_page': BN + 'how_to_go_beneath',
         'desc': ['Beneath also opens the way by sacrifice. Gather seven offerings close together (skulls, anvils, '
                  'gold, pig iron or black steel ingots placed on the ground as piles, gold or black steel plated '
                  'blocks), then, holding a scythe, kill a pig, goat or sheep within five blocks of them.',
                  'A small portal opens and the offerings are consumed; seven copper anvils will do. The underworld '
                  'spills into your world around it, with fire and netherrack, so do it far from home.'],
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:skeleton_skull'}]},
        # --- Staying alive ----------------------------------------------------------------------------
        {'key': 'juicer', 'deps': ['portal'], 'guide_page': BN + 'water',
         'title': 'Water from Mushrooms',
         'desc': ['There is no water below. Bring a barrel of it (it doesn\'t evaporate there), or make a '
                  'juicer from three leather, a stick and a knife: it presses mushrooms, or fresh fruit, into '
                  'drinking water.',
                  'Mushrooms grow everywhere below; some are poisonous raw, so learn which.'],
         'tasks': [{'item': 'beneath:juicer'}]},
        {'key': 'pebbles', 'deps': ['portal'],
         'title': 'Netherrack Tools', 'guide_page': BN + 'curious_blocks',
         'desc': ['Nether pebbles and blackstone pebbles lie on the ground. Four come from a cobblerack block, four '
                  'from a blackstone block. Chiselled, they become nether bricks and blackstone bricks, for building '
                  'and for what comes next.',
                  'Netherrack itself doesn\'t cave in; blackstone, cobblerack and nether bricks do.'],
         'tasks': [{'item': 'beneath:nether_pebble|beneath:blackstone_pebble', 'title': 'Nether or blackstone pebbles'}]},
        {'key': 'gleamflower', 'deps': ['portal'], 'shape': 'heart', 'optional': True,
         'title': 'A Light Below',
         'desc': ['The gleamflower glows and never needs fuel. Find it growing wild, or grow it from seed: a light '
                  'that lasts forever, Beneath or at home.'],
         'tasks': [{'item': 'beneath:gleamflower|beneath:seeds/gleamflower', 'title': 'Gleamflower or its seeds'}]},
        # --- Riches -----------------------------------------------------------------------------------
        {'key': 'gold', 'deps': ['portal'], 'guide_page': BN + 'ores_and_minerals',
         'title': 'Nether Gold',
         'desc': ['Gold replaces netherrack in common veins, richer the deeper you go below the lava sea. It drops TFC '
                  'native gold ore, ready for the crucible. Pyrite turns up in the upper gold veins, quartz in '
                  'netherrack and sylvite in blackstone. Your prospector\'s pick works here.'],
         'tasks': [{'item': 'tfc:ore/poor_native_gold|tfc:ore/normal_native_gold|tfc:ore/rich_native_gold',
                    'title': 'Native gold ore'}]},
        {'key': 'cursecoal', 'deps': ['portal'], 'guide_page': BN + 'ores_and_minerals',
         'title': 'Cursecoal',
         'desc': ['High in the Nether, above level 80, cursecoal replaces netherrack. It burns as hot as charcoal and '
                  'lasts as long. It is what the Hellforge runs on.'],
         'tasks': [{'item': 'beneath:cursecoal', 'count': 16}]},
        {'key': 'slime', 'deps': ['gold'], 'shape': 'heart', 'optional': True,
         'title': 'Slimed Netherrack',
         'desc': ['Above the lava, some netherrack is soaked with slime. It drops raw slime, which a quern grinds '
                  'into slimeballs, and which the altars value.'],
         'tasks': [{'item': 'beneath:raw_slime'}]},
        {'key': 'hellforge', 'deps': ['cursecoal', 'pebbles'], 'shape': 'gear', 'size': 1.5,
         'title': 'The Hellforge', 'guide_page': BN + 'hellforge',
         'desc': ['A forge far larger than the charcoal forge: a 3x3 bed of cursecoal piles inside 21 '
                  'hellbricks, with lava running in blackstone aqueducts at its four corners. Light it and it '
                  'heats and melts many things at once.',
                  'Hellbricks are nether bricks, magma cream (from magma cubes in the basalt deltas) and sulfur '
                  'powder. Blackstone aqueducts are blackstone bricks and mortar.'],
         'tasks': [{'item': 'beneath:hellbricks', 'count': 21}, {'item': 'beneath:blackstone_aqueduct', 'count': 4}]},
        # --- Farming ----------------------------------------------------------------------------------
        {'key': 'soul_farm', 'deps': ['portal'], 'guide_page': BN + 'crops',
         'title': 'Soul Farmland',
         'desc': ['Till soul soil with a hoe for soul farmland. Nether crops never die, but they need light, and '
                  'they feed on five nutrients (Death, Destruction, Decay, Sorrow and Flame): each crop adds one '
                  'and eats the other four. Hold a hoe to see them.',
                  'Crimson and warped roots, nether wart from the fortresses and gleamflowers can all be grown. '
                  'Sulfur, gunpowder, ghast tears and blaze powder are the fertilisers.'],
         'tasks': [{'item': 'beneath:seeds/crimson_roots|beneath:seeds/warped_roots|beneath:seeds/nether_wart',
                    'title': 'Nether crop seeds'}]},
        {'key': 'soul_clay', 'deps': ['soul_farm'], 'shape': 'heart', 'optional': True,
         'title': 'Soul Clay',
         'desc': ['Soul sand valleys hide soul clay, which gives ordinary clay. Cutting grass below gives crimson '
                  'and warped straw for thatch.'],
         'tasks': [{'item': 'beneath:soul_clay'}]},
        # --- Altars -----------------------------------------------------------------------------------
        {'key': 'altar', 'deps': ['pebbles', 'gold'], 'guide_page': BN + 'ancient_altar',
         'title': 'The Ancient Altar',
         'desc': ['Blackstone around a gold ingot, over black sand, makes an ancient altar. No blackstone? Soot and '
                  'cobblestone make it.',
                  'Each altar holds one stack. Sacrifices and enchanting need more altars on the same level, within '
                  'five blocks of a central one, and a cut gem to set them off.'],
         'tasks': [{'item': 'beneath:ancient_altar', 'count': 3}]},
        {'key': 'lost_page', 'deps': ['altar'], 'guide_page': BN + 'list_of_sacrifices',
         'title': 'Lost Pages',
         'desc': ['Fortresses, bastions and ruined portals keep lost pages. Read one on an altar with a gem: '
                  'it names a cost, a reward and a punishment. Lay the cost on the surrounding altars and use the '
                  'altar again.',
                  'Rewards include rich ores, large hides and even diamonds and rubies. They are halved if you '
                  'sacrifice in the overworld.'],
         'tasks': [{'item': 'beneath:lost_page'}]},
        {'key': 'tome', 'deps': ['lost_page'], 'shape': 'octagon', 'guide_page': BN + 'tomes',
         'title': 'Tomes',
         'desc': ['Blank tomes are rare finds in the same chests. Inscribed on an altar with a gem, a tome holds '
                  'one enchantment for one to five uses, and asks an offering each time.',
                  'This is the only way to enchant in the pack: lay the tool on the centre altar, the tomes and '
                  'their offerings around it, and use a gem.'],
         'tasks': [{'item': 'beneath:tome'}]},
        # --- Creatures --------------------------------------------------------------------------------
        {'key': 'leviathan', 'deps': ['portal'], 'shape': 'heart', 'optional': True,
         'title': 'The Blaze Leviathan',
         'desc': ['The largest thing below, and it throws fire. Bring armour, food and a way to reach it.'],
         'tasks': [{'type': 'kill', 'entity': 'beneath:blaze_leviathan', 'icon': 'minecraft:blaze_rod'}]},
        {'key': 'end', 'deps': ['hellforge', 'soul_farm', 'tome'], 'shape': 'gear', 'size': 2.0,
         'title': 'Dis Pater', 'subtitle': 'Lord of the underworld\'s riches.',
         'desc': ['You have fired the Hellforge, farmed the soul soil and bound a tome. The underworld\'s wealth is '
                  'yours.'],
         'tasks': [{'type': 'checkmark', 'icon': 'beneath:hellbricks'}]},
    ],
}
