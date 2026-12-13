# TerraFormaRoma, by Travelboy22. Chapter: Create: Gradus (group "opera"): tiered transmission.
# Limits: andesite (Create's own parts) 64 RPM / 2048 SU, bronze 96 / 4096, wrought iron 128 / 8192,
# steel 192 / 16384, black steel 256 / no load limit.
GUIDE = 'patchouli:liber_coloni patchouli:gradus/'

CHAPTER = {
    'key': 'gradus', 'order': 81, 'group': 'opera', 'icon': 'creategradus:bronze_cogwheel',
    'title': 'Create: Gradus', 'subtitle': 'Every axle has its breaking point.',
    'quests': [
        {'key': 'gradus', 'x': 0, 'y': 0, 'deps': ['ferrum.shafts'], 'shape': 'octagon',
         'title': 'Gradus', 'subtitle': 'Travelboy22\'s tiered transmission.',
         'desc': ['Create\'s own shafts, cogwheels, gearboxes and belts are andesite parts: they carry at most '
                  '64 RPM and 2,048 stress units. A network that turns faster or carries more than its weakest part '
                  'allows stalls, and the goggles name the part to blame. Nothing breaks.',
                  'Stronger metals carry more: bronze 96 RPM and 4,096 SU, wrought iron 128 and 8,192, steel 192 '
                  'and 16,384, black steel 256 with no load limit.'],
         'guide_page': GUIDE + 'tiers',
         'tasks': [{'type': 'advancement', 'advancement': 'creategradus:root', 'icon': 'creategradus:bronze_shaft'}]},
        {'key': 'book', 'x': 0, 'y': 2, 'deps': ['gradus'], 'optional': True, 'shape': 'heart',
         'title': 'The Wright\'s Gradus', 'desc': ['The mod\'s own book: a book plus any metal shaft, cogwheel or gearbox. It explains the tiers, shows '
                                                   'the recipes and has small tasks. Hold W over a metal part to watch its Ponder scene.'],
         'tasks': [{'item': 'book:creategradus:wrights_gradus'}]},
        {'key': 'stall', 'x': 2, 'y': 2, 'deps': ['gradus'], 'optional': True, 'shape': 'heart',
         'title': 'Overloaded', 'desc': ['Stall a network by asking too much of its parts, then fix it.'],
         'tasks': [{'type': 'advancement', 'advancement': 'creategradus:tutorials/overload/stall_cleared',
                    'icon': 'create:goggles'}]},
        {'key': 'bronze', 'x': 2, 'y': 0, 'deps': ['gradus'],
         'title': 'Bronze Transmission',
         'desc': ['Bronze shafts come from two bronze rods, cogwheels from a shaft and an ingot. A loaded 11x11 '
                  'water wheel already needs bronze.'],
         'tasks': [{'item': 'creategradus:bronze_shaft', 'count': 4}, {'item': 'creategradus:bronze_cogwheel', 'count': 2}]},
        {'key': 'bronze_big', 'x': 4, 'y': -1.5, 'deps': ['bronze'], 'optional': True,
         'title': 'Bronze Gearing',
         'desc': ['A large cogwheel is a shaft and a sheet; a gearbox is four cogwheels around an andesite casing. '
                  'The fast side of a step-up needs the stronger cog.'],
         'tasks': [{'item': 'creategradus:bronze_large_cogwheel'}, {'item': 'creategradus:bronze_gearbox'}]},
        {'key': 'encased', 'x': 4, 'y': 1.5, 'deps': ['bronze'], 'optional': True, 'shape': 'heart',
         'title': 'Encased', 'desc': ['Andesite or brass casing on a metal shaft or cogwheel keeps its tier. '
                                      'Tick this when you have encased one.'],
         'tasks': [{'type': 'checkmark', 'icon': 'create:andesite_casing'}]},
        {'key': 'iron', 'x': 4, 'y': 0, 'deps': ['bronze', 'ferrum.wrought_iron'],
         'title': 'Wrought Iron Transmission',
         'desc': ['Wrought iron parts carry 128 RPM and 8,192 stress units: enough for a mill of several wheels.'],
         'tasks': [{'item': 'creategradus:wrought_iron_shaft', 'count': 4},
                   {'item': 'creategradus:wrought_iron_cogwheel', 'count': 2}]},
        {'key': 'steel', 'x': 6, 'y': 0, 'deps': ['iron', 'ingenium.steel'],
         'title': 'Steel Transmission',
         'desc': ['Steel shafts and cogwheels carry 192 RPM and 16,384 stress units: room for the workshops of a '
                  'whole town.'],
         'tasks': [{'item': 'creategradus:steel_shaft', 'count': 4}, {'item': 'creategradus:steel_cogwheel', 'count': 2},
                   {'item': 'creategradus:steel_gearbox'}]},
        {'key': 'black_steel', 'x': 8, 'y': 0, 'deps': ['steel', 'vapor.black_steel'], 'shape': 'gear',
         'title': 'Black Steel Transmission',
         'desc': ['Black steel parts turn at up to 256 RPM and carry any load: the only line strong enough for the '
                  'full output of a steam engine.'],
         'tasks': [{'item': 'creategradus:black_steel_shaft', 'count': 4},
                   {'item': 'creategradus:black_steel_cogwheel', 'count': 2}]},
    ],
}
