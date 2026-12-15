# TerraFormaRoma, by Travelboy22. Chapter: Horreum (capstone), group "ages".
# Tom's Simple Storage, gated by the Imperial Charter, with Tom's full set; slow auto-crafting with Create's stock
# network; and Tom's Creative Crafting (71_horreum_travelboy.py), which the final quest needs.

CHAPTER = {
    'key': 'horreum', 'order': 70, 'group': 'ages', 'icon': 'toms_storage:storage_terminal',
    'title': 'Horreum',
    'subtitle': 'The capstone: a warehouse that knows what it holds, and a workshop that works alone.',
    'quests': [
        {'key': 'charter', 'x': 0, 'y': 0, 'deps': ['vapor.end'], 'shape': 'gear', 'size': 2.0,
         'title': 'The Imperial Charter',
         'subtitle': 'Proof of a province.',
         'desc': ['The Governor asks for one of everything that makes a province: a full bottle of wine, a '
                  'cheese (any kind, not rotten), black steel, a package delivered through your network, and paper to '
                  'write it all down.',
                  'Craft the Imperial Charter. It is needed once: for the heart of your Horreum.'],
         'tasks': [{'item': 'terraforma:imperial_charter'}]},
        {'key': 'connector', 'x': 2, 'y': 0, 'deps': ['charter'], 'shape': 'octagon',
         'title': 'The Inventory Connector', 'subtitle': 'The heart of the Horreum.',
         'desc': ['The connector links every chest, barrel, vault and crate touching it, or joined to it by '
                  'inventory cable, into one store.'],
         'tasks': [{'item': 'toms_storage:inventory_connector'}]},
        {'key': 'terminal', 'x': 4, 'y': 0, 'deps': ['connector'],
         'title': 'The Storage Terminal', 'desc': ['One screen, every item: search, sort and take.'],
         'tasks': [{'item': 'toms_storage:storage_terminal'}]},
        {'key': 'cables', 'x': 4, 'y': -2, 'deps': ['connector'],
         'title': 'Inventory Cables', 'desc': ['Cables carry the network from room to room.'],
         'tasks': [{'item': 'toms_storage:inventory_cable', 'count': 16},
                   {'item': 'toms_storage:inventory_cable_connector', 'count': 4}]},
        {'key': 'crates', 'x': 2, 'y': -2, 'deps': ['connector'], 'shape': 'heart', 'optional': True,
         'title': 'Crates for Big Things', 'desc': ['A Tom\'s crate holds TFC\'s huge items (anvils, '
                                                    'barrels, logs) that chests refuse.'],
         'tasks': [{'item': 'tomssimplestorageintfc:crate', 'count': 4}]},
        {'key': 'crafting_terminal', 'x': 6, 'y': 0, 'deps': ['terminal'],
         'title': 'The Crafting Terminal', 'desc': ['Craft straight from the whole Horreum.'],
         'tasks': [{'item': 'toms_storage:crafting_terminal'}]},
        {'key': 'wireless', 'x': 6, 'y': -2, 'deps': ['terminal'], 'shape': 'heart', 'optional': True,
         'title': 'Wireless Terminal', 'desc': ['Reach the Horreum from anywhere nearby.'],
         'tasks': [{'item': 'toms_storage:wireless_terminal|toms_storage:adv_wireless_terminal'}]},
        # --- More of Tom's storage --------------------------------------------------------------------
        {'key': 'adv_wireless', 'x': 8, 'y': -2, 'deps': ['wireless'], 'shape': 'heart', 'optional': True,
         'title': 'Advanced Wireless Terminal',
         'desc': ['A wireless terminal with black steel and a lens: reach the Horreum from much further away.'],
         'tasks': [{'item': 'toms_storage:adv_wireless_terminal'}]},
        {'key': 'filing_cabinet', 'x': 2, 'y': -4, 'deps': ['connector'], 'shape': 'heart', 'optional': True,
         'title': 'The Filing Cabinet', 'desc': ['A filing cabinet keeps many variants of the same item in one block: foods of different ages, worn '
                                                 'tools. It joins the network like a chest.'],
         'tasks': [{'item': 'toms_storage:filing_cabinet'}]},
        {'key': 'open_crate', 'x': 0, 'y': -4, 'deps': ['connector'], 'shape': 'heart', 'optional': True,
         'title': 'The Open Crate', 'desc': ['An open crate makes the space in front of it an inventory: whatever goes into it, by hopper, chute '
                                             'or the network, drops out as items in front. Use it to feed a belt or a fan.'],
         'tasks': [{'item': 'toms_storage:open_crate'}]},
        {'key': 'proxy', 'x': 4, 'y': -4, 'deps': ['cables'], 'optional': True,
         'title': 'The Inventory Proxy', 'desc': ['A proxy makes the inventory behind it reachable from all sides, '
                                                  'for pipes, funnels and machines.'],
         'tasks': [{'item': 'toms_storage:inventory_proxy'}]},
        {'key': 'filters', 'x': 6, 'y': -4, 'deps': ['cables'], 'optional': True,
         'title': 'Filters', 'desc': ['An item filter on a cable connector or proxy decides which items may pass: '
                                      'grain to the granary, ore to the smithy. A tag filter matches whole families '
                                      'of items.'],
         'tasks': [{'item': 'toms_storage:item_filter'}, {'item': 'toms_storage:tag_item_filter'}]},
        {'key': 'hopper', 'x': 8, 'y': -4, 'deps': ['filters'], 'shape': 'heart', 'optional': True,
         'title': 'The Inventory Hopper', 'desc': ['A basic inventory hopper moves items between the network and '
                                                   'the block it faces, with a filter if you give it one.'],
         'tasks': [{'item': 'toms_storage:basic_inventory_hopper'}]},
        {'key': 'level_emitter', 'x': 10, 'y': -4, 'deps': ['filters'], 'shape': 'heart', 'optional': True,
         'title': 'The Level Emitter', 'desc': ['It gives a redstone signal when the Horreum holds more (or fewer) '
                                                'than a set count of an item: a bell for a low granary.'],
         'tasks': [{'item': 'toms_storage:level_emitter'}]},
        {'key': 'framed', 'x': 4, 'y': -6, 'deps': ['cables'], 'shape': 'heart', 'optional': True,
         'title': 'Hidden Cables', 'desc': ['Framed cables and connectors take the look of any block, so the network '
                                            'hides in your walls.'],
         'tasks': [{'item': 'toms_storage:inventory_cable_framed', 'count': 8}]},
        # --- The rail-fed Horreum --------------------------------------------------------------------
        {'key': 'interface', 'x': 6, 'y': 2, 'deps': ['terminal', 'vapor.stock'],
         'title': 'The Inventory Interface', 'subtitle': 'Where the rails meet the warehouse.',
         'desc': ['An inventory interface exposes the whole Horreum as one inventory. Put a Create packager '
                  'against it and the Horreum joins your stock network: trains can deliver to it, and '
                  'orders can be filled from it.'],
         'tasks': [{'item': 'toms_storage:inventory_interface'}]},
        {'key': 'fed_by_rail', 'x': 8, 'y': 2, 'deps': ['interface'], 'shape': 'octagon',
         'title': 'Fed by Rail',
         'desc': ['Link the packager at the interface into your stock network and let a train bring the '
                  'harvest of a distant farm straight into the Horreum. Tick this when it works.'],
         'tasks': [{'type': 'checkmark'}]},
        # --- The officina: slow auto-crafting --------------------------------------------------------
        {'key': 'officina', 'x': 10, 'y': 2, 'deps': ['fed_by_rail', 'ingenium.crafter'], 'shape': 'octagon',
         'title': 'The Officina', 'subtitle': 'A workshop that never sleeps.',
         'desc': ['A factory gauge watches the stock of one item in your network. When it runs low, it '
                  'orders the ingredients, sends them to mechanical crafters (or a mixer, a press...) and '
                  'returns the product to the Horreum.',
                  'It is slow and it is visible: watch the packages travel. Set one up to keep a stock of '
                  'something you use every day.'],
         'tasks': [{'item': 'create:factory_gauge', 'count': 2}]},
        {'key': 'requester', 'x': 10, 'y': 4, 'deps': ['officina'], 'shape': 'heart', 'optional': True,
         'title': 'Standing Orders', 'desc': ['A redstone requester sends a fixed order whenever it gets a '
                                              'signal: bread to the kitchen every morning.'],
         'tasks': [{'item': 'create:redstone_requester'}]},
        {'key': 'end', 'x': 14, 'y': 2, 'deps': ['officina', 'crafting_terminal', 'orders.creative_crafting', 'orders.pattern_provider'], 'shape': 'gear', 'size': 2.5,
         'title': 'Provincia',
         'subtitle': 'Finis... for now.',
         'desc': ['From a handful of flint to a province: fields watered by aqueducts, grain ground by water '
                  'wheels, cheese in the cellar, wine in the bottle, trains on the line and a Horreum that '
                  'keeps itself stocked.',
                  'Ave, Governor. The province is yours.'],
         'tasks': [{'type': 'checkmark'}]},
    ],
}
