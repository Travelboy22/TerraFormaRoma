# TerraFormaRoma, by Travelboy22. Horreum quest for Tom's Creative Crafting: ordering from the Horreum
# makes the Officina's factory gauges craft what is missing.
EXTEND = {'chapter': 'horreum', 'quests': [
    {'key': 'creative_crafting', 'x': 12, 'y': 5, 'deps': ['officina', 'interface'],
     'shape': 'octagon', 'title': 'Orders from the Horreum',
     'subtitle': 'Ask the granary, and the workshops answer.',
     'desc': ['With Tom\'s Creative Crafting, an order placed at a storage terminal is passed to your '
              'factory gauges, which craft it from what the Horreum holds.',
              'Set-up: a Create packager against an Inventory Interface on the storage network, with a stock '
              'link on that packager tuned to the factory\'s network. The factory must send finished goods '
              'back into storage.',
              'The Logistics Ledger (a book plus a factory gauge, stock link, packager or storage terminal) '
              'explains it step by step.'],
     'tasks': [{'item': 'create:factory_gauge', 'count': 4}, {'item': 'create:stock_link'},
               {'item': 'toms_storage:inventory_interface'}]},
]}
