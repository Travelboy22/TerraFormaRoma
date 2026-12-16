# TerraFormaRoma, by Travelboy22. Liber Coloni, category: What's Different.
CATEGORY = {
    'key': 'changes', 'name': 'What\'s Different', 'icon': 'tfc:metal/ingot/wrought_iron',
    'description': 'Recipes and rules that differ from plain TFC, Create and the other mods, and why.',
    'entries': [
        {'key': 'vanilla_items', 'name': 'Vanilla Item Swaps', 'icon': 'tfc:wood/chest/oak', 'pages': [
            {'title': 'No Vanilla Shortcuts',
             'text': 'Some vanilla items have no recipe in a TFC world. Wherever another mod\'s recipe asks for one, '
                     'the pack asks for the TFC version instead, so every recipe can be made:'},
            {'text': '$(li)chest: any TFC chest$(li)barrel: a TFC barrel$(li)crafting table: a TFC workbench'
                     '$(li)torch: a TFC torch$(li)campfire: a TFC firepit$(li)honeycomb: Firmalife beeswax'
                     '$(li)ink sac: any black dye$(li)bucket: a TFC wooden bucket$(li)blaze rod: a steel rod'},
            {'title': 'Still Without a Recipe',
             'text': 'The vanilla bucket and crafting table still can\'t be made; you never need them. Ink sacs only '
                     'drop from squid, so schedules and the like take black dye.$(br2)The vanilla '
                     '$(item)copper block$() takes any nine copper ingots, TFC\'s included, so locomotive boilers can '
                     'be restyled (it weathers in the open).'},
        ]},
        {'key': 'metals', 'name': 'Create Speaks TFC Metal', 'icon': 'tfc:metal/sheet/copper', 'pages': [
            {'title': 'Sheets Are Plates',
             'text': 'Every TFC $(item)sheet$() counts as Create\'s matching plate. Wherever Create says '
                     '$(thing)iron$(), it means TFC $(item)wrought iron$(): ingot, sheet and block.$(br2)Create\'s '
                     '"obsidian plate" is a $(item)black steel sheet$(), so railway casing, and with it Create trains, '
                     'waits for black steel.'},
            {'title': 'The Mechanised Anvil',
             'text': 'A $(thing)mechanical press$() turns a TFC $(item)double ingot$() into a $(item)sheet$(), for '
                     'twelve metals from copper to steel. Create\'s ingot-to-plate pressing is gone.$(br2)The '
                     '$(thing)heated mixer$() makes brass the TFC way: 9 copper and 1 zinc ingot give 10 brass '
                     'ingots.'},
            {'title': 'Zinc',
             'text': 'Create\'s zinc ore doesn\'t generate. Get zinc from TFC $(item)sphalerite$(). Create track still '
                     'takes zinc nuggets; nine come from a TFC zinc ingot.'},
        ]},
        {'key': 'milling', 'name': 'Milling and Food', 'icon': 'create:millstone', 'pages': [
            {'title': 'Minerals by Machine',
             'text': 'The $(thing)millstone$() and $(thing)crushing wheels$() grind everything TFC, Firmalife and AFC '
                     'grind on a quern that isn\'t food: ores, flux, powders, dyes and spices. Each recipe has a '
                     'chance of a bonus output.'},
            {'title': 'Food in the Mill',
             'text': 'The millstone also grinds what the quern grinds as food: $(thing)grain to flour$(), olives to '
                     'paste, masa flour, soybean paste and smashed grapes. It refuses rotten food. Its flour starts '
                     'fresh; the hand quern keeps the grain\'s age.$(br2)The heated mixer makes olive oil water from '
                     'olive paste and water, as TFC does in a pot.'},
            {'title': 'The Quern by Hand',
             'text': 'Put a $(item)handstone$() on the quern, then use it: lay grain on the stone and turn the handle '
                     'round with the mouse; every full turn grinds once. Most TFC workstations work this way in the '
                     'pack (Hands-On TerraFirmaCraft).$(br2)The sheet of paper beside a station opens TFC\'s usual screen; sneak-use keeps TFC\'s own sneak action.'},
        ]},
        {'key': 'prospecting', 'name': 'Prospecting Down', 'icon': 'tfc:metal/propick/bronze', 'pages': [
            {'spotlight': 'tfc:metal/propick/bronze', 'title': 'A Column to Bedrock',
             'text': 'Right-click stone with a prospector\'s pick: it surveys the ground straight below that block, '
                     'all the way to bedrock, and lists every ore it finds with its depth and grade.'},
            {'title': 'Better Metal, Wider Column',
             'text': '$(li)$(thing)Copper$(): 1x1$(li)$(thing)Bronzes$(): 3x3$(li)$(thing)Wrought iron$(): 5x5'
                     '$(li)$(thing)Steel$(): 7x7$(li)$(thing)Black steel$(): 9x9$(li)$(thing)Red and blue steel$(): '
                     '11x11$(br2)$(thing)Sneak$() and right-click for TerraFirmaCraft\'s own scan of the area around '
                     'you.'},
            {'title': 'Ore Veins in EMI',
             'text': 'Hover over any ore, mined ore or small surface nugget and press $(item)R$(): $(thing)Firma '
                     'Veins$() shows every vein it comes from, with its grades, the rocks it forms in, its depth, how '
                     'rare it is and where it is found. $(item)U$() on a raw rock lists the veins inside it.'},
        ]},
        {'key': 'supports', 'name': 'Mine Supports', 'icon': 'firmafulcra:wrought_iron_girder', 'pages': [
            {'title': 'Beyond the Timber Beam',
             'text': 'TFC\'s wooden supports are still here. $(thing)Firma Fulcra$() adds more for every age:'
                     '$(li)$(item)Rubble$(): loose rocks and mortar$(li)$(item)Timber frame$(): posts 4 high, any wood$(li)$(item)Masonry$(): columns with a capital, '
                     'arches up to 7 wide$(li)$(item)Iron girder$(): spans of 9$(li)$(item)Steel truss$(): spans up '
                     'to 13$(li)$(item)Roman concrete$(): a poured vault, no posts'},
            {'title': 'Where to Read More',
             'text': 'Each one holds a different area around it; the Support Indicator shows exactly what is held. '
                     'Iron, steel, stone and concrete don\'t burn.$(br2)The TFC field guide has a $(thing)Mine '
                     'Supports$() chapter with every build, and the Firma Fulcra quest chapter (under Opera) walks you '
                     'through them.'},
        ]},
        {'key': 'rules', 'name': 'Rules Worth Knowing', 'icon': 'create:belt_connector', 'pages': [
            {'title': 'Short Belts',
             'text': 'Create $(thing)conveyor belts$() reach at most $(item)5 blocks$() in this pack. Chain several, '
                     'or use chutes and funnels. Create track goes down at most 128 blocks at a time.'},
            {'title': 'Coal and Furnaces',
             'text': 'TFC\'s $(item)bituminous coal$() and $(item)lignite$() are not furnace fuel: furnaces and the '
                     '$(l:create/steam)Fornax$() won\'t take them. Use charcoal. The exception is a '
                     '$(l:railways/trains)Traveler\'s Railways locomotive$(), which burns TFC coal happily.'},
            {'title': 'Backpacks',
             'text': 'Sophisticated Backpacks use a $(item)steel rod$() wherever they asked for a blaze rod. The '
                     '$(thing)pump upgrade$() can place fluids in the world, so it needs a red or blue steel bucket '
                     'to craft.'},
            {'title': 'Fixed and Hidden',
             'text': 'Some broken recipes and loot from other mods were repaired (magma rock drops its loose rock, '
                     'tumbleweeds spawn). Items that can\'t be made, such as Astikor carts in ArborFirmaCraft woods, '
                     'are hidden from EMI.'},
            {'title': 'Obsidian and the Nether',
             'text': 'Volcanoes (shield volcanoes, stratovolcanoes, cinder cones and tuyas) hold $(item)obsidian$() '
                     'inside their basalt and other volcanic rock, thickest around old vents; obsidian shards lie on '
                     'the surface above. A $(thing)steel pickaxe$() or better mines it. Water poured on lava makes it '
                     'too.$(br2)An obsidian portal lit with flint and steel (flint and a steel rod) leads to the Nether.'},
            {'title': 'Nether or Beneath?',
             'text': 'The same place. The game calls it $(thing)the Nether$(), with its five usual biomes. The '
                     '$(thing)Beneath$() mod rebuilds it in TFC\'s style, and its pages in the TFC field guide call it '
                     '"the Beneath".$(br2)Beneath\'s sacrifice opens a portal too (seven offerings and a scythe). The '
                     '$(thing)Infernum$() quest chapter walks you through both, and what to do below.'},
            {'title': 'Safe Arrival',
             'text': 'For your first day, and two minutes after every respawn, predators and monsters near you '
                     'keep away. Bears, big cats, wolves, foxes and hyenas drop their meat when hunted.'},
        ]},
    ],
}
