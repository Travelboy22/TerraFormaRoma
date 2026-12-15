# TerraFormaRoma, by Travelboy22. Horreum quests for Travelboy22's Tom's add-ons:
#   Tom's Creative Crafting: ordering from the Horreum makes the Officina's factory gauges craft what is missing.
#   Tom's Applicable Energies: the Pattern Provider fills a machine straight from the Horreum.
# Chapter: Orders from the Horreum (group "opera"), Travelboy22's two Tom's Simple Storage add-ons.
GUIDE = 'patchouli:liber_coloni patchouli:horreum/'
CHAPTER = {
    'key': 'orders', 'order': 92, 'group': 'opera', 'icon': 'tomsapplicableenergies:pattern_provider',
    'title': 'Orders from the Horreum', 'subtitle': 'Tom\'s Creative Crafting and Tom\'s Applicable Energies.',
    'quests': [
    {'key': 'creative_crafting', 'x': 0, 'y': 0, 'deps': ['horreum.officina', 'horreum.interface'],
     'shape': 'octagon', 'title': 'Orders from the Horreum',
     'subtitle': 'Ask the granary, and the workshops answer.',
     'desc': ['With Tom\'s Creative Crafting, an order placed at a storage terminal is passed to your factory '
              'gauges, which craft it from what the Horreum holds.',
              'Set-up: this pack has Create: Factory Logistics, so use the packager way. Put a Packager against an '
              'Inventory Interface of the storage and a Stock Link on that packager, tuned to the factory\'s '
              'network. Ingredients leave as packages, the normal Create way: by Frogport and chain conveyor, or by '
              'belt and chute, to a packager with a sign naming its address on each machine. Finished goods go back '
              'through any Inventory Interface.',
              'The Logistics Ledger (a book plus a factory gauge, stock link, packager or storage terminal) '
              'explains it step by step.'],
     'guide_page': GUIDE + 'orders',
     'tasks': [{'item': 'create:factory_gauge', 'count': 4}, {'item': 'create:stock_link'},
               {'item': 'toms_storage:inventory_interface'}]},
    {'key': 'ledger', 'x': 2, 'y': 0, 'deps': ['creative_crafting'], 'shape': 'heart', 'optional': True,
     'title': 'The Logistics Ledger', 'subtitle': 'Every step, written down.',
     'desc': ['A book plus a factory gauge, stock link, packager or storage terminal makes the Logistics Ledger. '
              'It walks through the set-up and what to do when an order stalls.'],
     'tasks': [{'item': 'book:tomscreativecrafting:logistics_ledger'}]},
    {'key': 'pattern_provider', 'x': 0, 'y': 2, 'deps': ['horreum.crafting_terminal', 'horreum.interface'],
     'shape': 'octagon', 'title': 'The Pattern Provider',
     'subtitle': 'Write the recipe once.',
     'desc': ['Tom\'s Applicable Energies adds the Pattern Provider: put it on your storage cable and face it '
              'at a machine. Write up to 9 patterns into it, and everything they make can be ordered from the '
              'storage terminal. The provider fills the machine straight from the Horreum.',
              'Processing patterns suit furnaces, basins and presses; crafting patterns work with a TFC '
              'workbench or a grid of Mechanical Crafters. Orders chain with your factory gauges.',
              'The Pattern Handbook (a book plus a Pattern Provider) explains it all.'],
     'guide_page': GUIDE + 'orders',
     'tasks': [{'item': 'tomsapplicableenergies:pattern_provider'},
               {'item': 'book:tomsapplicableenergies:pattern_handbook'}]},
],
}
