# TerraFormaRoma, by Travelboy22. Liber Coloni, category: The Horreum.
CATEGORY = {
    'key': 'horreum', 'name': 'The Horreum', 'icon': 'terraforma:imperial_charter',
    'description': 'The great warehouse: the Imperial Charter, Tom\'s storage, and crafting to order.',
    'entries': [
        {'key': 'charter', 'name': 'The Imperial Charter', 'icon': 'terraforma:imperial_charter', 'pages': [
            {'spotlight': 'terraforma:imperial_charter', 'title': 'The Imperial Charter',
             'text': 'Proof of everything a province makes. It is the key to the Horreum.'},
            {'title': 'What It Takes',
             'text': 'Shapeless:$(li)a bottle that $(thing)really holds wine$() (Firmalife)$(li)a Firmalife '
                     '$(thing)cheese$() that is not rotten$(li)a $(item)black steel ingot$()$(li)a Create '
                     '$(item)package$()$(li)2 $(item)paper$()$(br2)Empty bottles, water and rotten cheese are refused.'},
        ]},
        {'key': 'storage', 'name': 'Building the Horreum', 'icon': 'toms_storage:inventory_connector', 'pages': [
            {'spotlight': 'toms_storage:inventory_connector', 'title': 'Inventory Connector',
             'text': 'The heart of the Horreum: planks, brass mechanisms and chests around the Imperial Charter.'},
            {'title': 'Tom\'s Simple Storage',
             'text': 'Chests and crates touching the connector, or joined by $(item)cables$(), become one store. A '
                     '$(thing)storage terminal$() shows it all; a $(thing)crafting terminal$() crafts from it; a '
                     '$(thing)wireless terminal$() works from afar.$(br2)The $(thing)TFC crate$() holds big items '
                     'chests refuse: anvils, barrels, logs.'},
            {'title': 'Wireless Terminals',
             'text': 'TFC has no ender pearls or netherite, so in this pack the $(item)wireless terminal$() takes an '
                     '$(item)emerald$() instead of an ender pearl, and the $(item)advanced wireless terminal$() is a '
                     'wireless terminal with two black steel sheets and a TFC lens. $(item)N$() opens it.'},
            {'title': 'Fed by Rail',
             'text': 'An $(thing)inventory interface$() lets machines and trains reach the store. With a Create '
                     'packager against it, Create\'s stock network counts the Horreum as stock, and packages keep TFC '
                     'food dates, so food still decays on its way.'},
        ]},
        {'key': 'orders', 'name': 'Crafting to Order', 'icon': 'create:factory_gauge', 'pages': [
            {'title': 'Tom\'s Creative Crafting',
             'text': 'Order an item at a Tom\'s terminal, and Create $(thing)factory gauges$() on a linked network '
                     'send for the ingredients, craft it and return it to storage.'},
            {'title': 'Setting Up',
             'text': '$(li)A $(item)Stock Link$() placed straight on an $(item)Inventory Interface$() of the storage, '
                     'tuned to the factory\'s network.$(li)On each machine a $(item)Packager$() with a sign naming its '
                     'address; the storage hands ingredients straight to it (within 64 blocks).$(li)Factory gauges set '
                     'up as usual.$(li)Results going back into any Inventory Interface.'},
            {'title': 'Ordering',
             'text': 'Craftable items show dimmed in the terminal, marked $(thing)Craft$(). Click to order; '
                     'middle-click to order more of something you have. The order screen shows what will be crafted, '
                     'taken or is missing. Sub-parts are crafted first. The button beside the terminal opens the '
                     'orders list.$(br2)The $(thing)Logistics Ledger$() explains more.'},
            {'spotlight': 'tomsapplicableenergies:pattern_provider', 'title': 'The Pattern Provider',
             'text': 'From Tom\'s Applicable Energies. Put it on the storage cable and face it at a machine; it fills '
                     'the machine straight from storage.'},
            {'title': 'Writing Patterns',
             'text': 'Right-click the provider. It holds 9 patterns. $(thing)Processing$(): ingredients and results '
                     'with amounts, for furnaces, basins and presses. $(thing)Crafting$(): a 3x3 recipe, for a grid '
                     'of Mechanical Crafters (a TFC workbench does not count). Everything the patterns make can be ordered at the terminal, '
                     'chained with your gauges.$(br2)The $(thing)Pattern Handbook$() explains more.'},
        ]},
    ],
}
