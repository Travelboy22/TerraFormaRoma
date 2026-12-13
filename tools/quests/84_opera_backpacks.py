# TerraFormaRoma, by Travelboy22. Chapter: Sophisticated Backpacks (group "opera").
# Upgrades that need ender pearls (magnet, feeding, refill, void) are left out: TFC has no endermen.
# The pump upgrade needs a red or blue steel bucket in this pack (it can place fluids in the world).

CHAPTER = {
    'key': 'backpacks', 'order': 84, 'group': 'opera', 'icon': 'sophisticatedbackpacks:backpack',
    'layout': 'auto',  # x/y computed by quest_layout.py
    'title': 'Sophisticated Backpacks', 'subtitle': 'Carry the province on your back.',
    'quests': [
        {'key': 'backpack', 'x': 0, 'y': 0, 'deps': ['lapidea.copper_anvil'], 'shape': 'octagon',
         'title': 'A Backpack',
         'desc': ['Leather, string and a chest make a backpack: 27 slots you can wear, and open with B. Place it on '
                  'the ground with sneak and right-click.'],
         'tasks': [{'item': 'sophisticatedbackpacks:backpack'}]},
        {'key': 'copper', 'x': 2, 'y': 0, 'deps': ['backpack'],
         'title': 'Copper Backpack', 'desc': ['Copper ingots around a backpack: more slots, and its contents stay.'],
         'tasks': [{'item': 'sophisticatedbackpacks:copper_backpack'}]},
        {'key': 'iron', 'x': 4, 'y': 0, 'deps': ['copper', 'ferrum.wrought_iron'],
         'title': 'Iron Backpack', 'desc': ['Wrought iron counts as iron: another row of slots and upgrade slots.'],
         'tasks': [{'item': 'sophisticatedbackpacks:iron_backpack'}]},
        {'key': 'gold', 'x': 6, 'y': 0, 'deps': ['iron'],
         'title': 'Gold Backpack', 'tasks': [{'item': 'sophisticatedbackpacks:gold_backpack'}],
         'desc': ['Gold ingots around an iron backpack.']},
        {'key': 'diamond', 'x': 8, 'y': 0, 'deps': ['gold'], 'optional': True, 'shape': 'heart',
         'title': 'Diamond Backpack', 'desc': ['Eight cut diamonds around a gold backpack. Mine kimberlite in gabbro, deep down, and cut it with '
                                               'sandpaper.'],
         'tasks': [{'item': 'sophisticatedbackpacks:diamond_backpack'}]},
        {'key': 'base', 'x': 4, 'y': 2, 'deps': ['iron'],
         'title': 'Upgrade Base', 'desc': ['Iron, leather and string: the base every upgrade starts from.'],
         'tasks': [{'item': 'sophisticatedbackpacks:upgrade_base', 'count': 2}]},
        {'key': 'pickup', 'x': 6, 'y': 2, 'deps': ['base'],
         'title': 'Pickup and Filter',
         'desc': ['A pickup upgrade puts what you walk over straight into the backpack; a filter upgrade decides '
                  'what goes in and out. A sticky piston is a piston with TFC glue.'],
         'tasks': [{'item': 'sophisticatedbackpacks:pickup_upgrade'}, {'item': 'sophisticatedbackpacks:filter_upgrade'}]},
        {'key': 'stack', 'x': 6, 'y': 4, 'deps': ['base'],
         'title': 'Bigger Stacks',
         'desc': ['A stack upgrade lets each slot hold more. The starter tier is eight copper blocks around an upgrade '
                  'base; tier 1 is eight wrought iron blocks.'],
         'tasks': [{'item': 'sophisticatedbackpacks:stack_upgrade_starter_tier'}]},
        {'key': 'stack_1', 'x': 8, 'y': 4, 'deps': ['stack'], 'optional': True, 'shape': 'heart',
         'title': 'Stack Upgrade Tier 1', 'desc': ['Even more per slot.'],
         'tasks': [{'item': 'sophisticatedbackpacks:stack_upgrade_tier_1'}]},
        {'key': 'crafting', 'x': 8, 'y': 2, 'deps': ['pickup'], 'optional': True,
         'title': 'A Workbench on Your Back', 'desc': ['The crafting upgrade puts a crafting grid in the backpack.'],
         'tasks': [{'item': 'sophisticatedbackpacks:crafting_upgrade'}]},
        {'key': 'house', 'x': 8, 'y': 0.9, 'deps': ['pickup'], 'optional': True, 'shape': 'heart',
         'title': 'Housekeeping',
         'desc': ['Hold the backpack and sneak-right-click a chest. Restock fills the backpack from it; deposit empties '
                  'the backpack into it. Compacting packs four of a thing into its block (2x2 recipes only).'],
         'tasks': [{'item': 'sophisticatedbackpacks:restock_upgrade'}, {'item': 'sophisticatedbackpacks:deposit_upgrade'},
                   {'item': 'sophisticatedbackpacks:compacting_upgrade'}]},
        {'key': 'tank', 'x': 10, 'y': 2, 'deps': ['crafting'], 'optional': True, 'shape': 'heart',
         'title': 'A Water Tank', 'desc': ['The tank upgrade carries fluid: water for the road.'],
         'tasks': [{'item': 'sophisticatedbackpacks:tank_upgrade'}]},
    ],
}
