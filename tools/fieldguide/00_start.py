# TerraFormaRoma, by Travelboy22. Liber Coloni, category: Start Here.
CATEGORY = {
    'key': 'start', 'name': 'Start Here', 'icon': 'minecraft:book',
    'description': 'What TerraFormaRoma is, how the ages and quests work, and where to look things up.',
    'entries': [
        {'key': 'welcome', 'name': 'Ave, Colonus!', 'icon': 'minecraft:book', 'priority': True, 'pages': [
            {'title': 'Ave, Colonus!',
             'text': '$(thing)TerraFormaRoma$() is $(l:tfc:getting_started/introduction)TerraFirmaCraft$() with '
                     '$(thing)Create$() and a Roman theme. The world is harsh: food rots, the climate matters, and '
                     'metal must be smelted, worked and welded by hand.$(br2)Your road leads from flint through '
                     'bronze and iron to Roman engineering, steam and railways. At the end waits the '
                     '$(thing)Horreum$(): a great warehouse your trains keep full.'},
            {'title': 'No Machines for Show',
             'text': 'There are no voltage tiers, no electricity and no space. Machines are few, visible and slow; '
                     'what grows is your $(thing)logistics$(): water, roads, carts, trains and storage.$(br2)Food and '
                     'drink are a real economy. Farm, mill, press, preserve and age, and move goods across your '
                     'land. The end goal is a $(thing)province$(), not a power grid.'},
            {'title': 'This Book',
             'text': '$(thing)Liber Coloni$() (the colonist\'s book) covers what $(thing)this pack$() adds or '
                     'changes: recipes that differ from plain TFC and Create, the machines and mods made for the '
                     'pack, and settings worth knowing.$(br2)For TFC itself (knapping, pottery, metalworking, food), '
                     'read TFC\'s own $(thing)Field Guide$(). Links in this book that point there open it directly.'},
            {'title': 'A Lost Copy',
             'crafting': 'terraforma:liber_coloni', 'output': 'patchouli:guide_book',
             'web': 'Shapeless: a $(item)Book$() and any $(item)red dye$().',
             'text': 'Every colonist gets this book on first join. A lost copy: a book and red dye.'},
        ]},
        {'key': 'ages', 'name': 'The Ages and the Quests', 'icon': 'tfc:metal/anvil/bronze', 'pages': [
            {'title': 'Measured in Anvils',
             'text': 'Progress is measured in $(thing)anvils$(), as the Romans measured it in metal. Each age opens '
                     'with a new one: $(item)copper$(), $(item)bronze$(), $(item)wrought iron$(), $(item)steel$() and '
                     '$(item)black steel$().$(br2)The quest book (FTB Quests) follows the same road, in ten chapters.'},
            {'title': 'The Chapters',
             'text': '$(li)$(thing)Ave, Colonus!$(): start here.$(li)$(thing)Aetas Lapidea$(): the Stone Age, up to '
                     'the copper anvil.$(li)$(thing)Aes$(): bronze, bread, brewing, carts and roads.'
                     '$(li)$(thing)Ferrum$(): iron, then Create on horse and water power, and Via Romana.'
                     '$(li)$(thing)Ingenium$(): steel, aqueducts and pumps, windmills and brass machines.'},
            {'text': '$(li)$(thing)Vapor$(): black steel, steam and Create trains.$(li)$(thing)Horreum$(): the '
                     'Imperial Charter and the great warehouse.$(li)$(thing)Agricultura$() and $(thing)Popina$(): '
                     'farming, cheese, wine and Roman cooking, alongside the ages.$(li)$(thing)Consilia$(): tips.'},
            {'title': 'Opera',
             'text': 'The $(thing)Opera$() group has a chapter for each big mod, so you can follow one from start '
                     'to finish: $(l:millrace/big_wheels)Create: Millrace$(), $(l:gradus/tiers)Create: Gradus$(), '
                     '$(l:aquaeductus/overview)Create: Aquaeductus$(), $(l:railways/overview)Traveler\'s Railways$() '
                     'and Sophisticated Backpacks. Each opens when its age does. Tom\'s storage is the '
                     '$(l:horreum/storage)Horreum$() itself.'},
            {'title': 'Quest Shapes',
             'text': '$(li)Squares are the main road.$(li)$(thing)Octagons$() open a new age or a major step.'
                     '$(li)$(thing)Gears$() close an age.$(li)$(thing)Hearts$() are optional side roads.'
                     '$(li)$(thing)Circles$() explain a mechanic.$(br2)Quests are shared per team: make one with '
                     '$(item)/ftbteams party create$() and invite your friends.'},
            {'title': 'The Goal',
             'text': 'Vapor ends with a letter from the Governor: bring proof of all you have built, and he grants a '
                     'charter to found a horreum. Craft the $(l:horreum/charter)Imperial Charter$(), build the '
                     'Horreum, feed it by rail, and let your officina craft by itself. The last quest is '
                     '$(thing)Provincia$().'},
        ]},
        {'key': 'lookup', 'name': 'Looking Things Up', 'icon': 'minecraft:spyglass', 'pages': [
            {'title': 'Recipes and Uses',
             'text': '$(thing)EMI$() shows every recipe in the pack, including the ones changed here. Hover over an '
                     'item and press $(item)R$() for its recipes or $(item)U$() for its uses.$(br2)Over a Create item, '
                     'hold $(item)W$() to watch its $(thing)Ponder$() scene: an animated how-to. Travelboy22\'s mods '
                     'have Ponder scenes too.'},
            {'title': 'The Handbooks',
             'text': 'Several mods bring their own book. Each is crafted from a $(item)book$() and one of the mod\'s '
                     'items, which stays in the grid:$(li)$(thing)Millwright\'s Handbook$(): Create: Millrace'
                     '$(li)$(thing)Wright\'s Gradus$(): Create: Gradus$(li)$(thing)De Aquaeductu$(): Create: '
                     'Aquaeductus$(li)$(thing)Railway Handbook$(): Traveler\'s Railways'},
            {'text': '$(li)$(thing)Logistics Ledger$(): Tom\'s Creative Crafting$(li)$(thing)Pattern Handbook$(): '
                     'Tom\'s Applicable Energies$(li)$(thing)Vade Mecum for '
                     'Innkeepers$(): Caupona$(br2)This book gives the short version and what the pack changes; the '
                     'handbooks go into every detail.'},
            {'title': 'Maps',
             'text': 'Xaero\'s minimap is on screen; the world map opens with $(item)M$(). Set waypoints at home, '
                     'mines and ore finds. $(thing)Jade$() names the block you look at, and TFC Ore Tooltips shows '
                     'which rock an ore sits in.'},
        ]},
        {'key': 'keys', 'name': 'Keys Worth Knowing', 'icon': 'minecraft:tripwire_hook', 'pages': [
            {'title': 'Keys Worth Knowing',
             'text': '$(li)$(item)K$(): shaders on or off$(li)$(item)O$(): shader packs$(li)$(item)M$(): world map'
                     '$(li)$(item)J$(): world generation viewer (TFC GenViewer)$(li)$(item)B$(): backpack'
                     '$(li)$(item)N$(): wireless storage terminal$(li)$(item)V$(): set an item down as a pile'},
            {'text': '$(li)$(item)H$(): chisel mode$(li)$(item)G$(): Auto Ride along a road$(li)$(item)Z$() / '
                     '$(item)X$(): slower or faster gait on a horse$(li)$(item)R$(): cart action$(li)$(item)U$(): '
                     'waypoints, keypad $(item)+$() an instant waypoint$(br2)Keys you rarely need are unbound; set '
                     'any of them under Options, Controls.'},
        ]},
    ],
}
