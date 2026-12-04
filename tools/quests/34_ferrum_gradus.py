# TerraFormaRoma, by Travelboy22. Ferrum quests for Create: Gradus: tiered kinetic parts. Every shaft,
# cogwheel and gearbox has a tier, and a network that turns faster or carries more load than its weakest part
# allows stalls (Create's overstress; nothing breaks). Limits: andesite (Create's own parts) 64 RPM / 2048 SU,
# bronze 96 / 4096, wrought iron 128 / 8192, steel 192 / 16384, black steel 256 / no load limit.
EXTEND = {'chapter': 'ferrum', 'quests': [
    {'key': 'gradus', 'x': 6, 'y': 7, 'deps': ['shafts'], 'shape': 'octagon',
     'title': 'Gradus', 'subtitle': 'Every axle has its breaking point.',
     'desc': ['Create\'s own shafts, cogwheels, gearboxes and belts are andesite parts: they carry at most '
              '64 RPM and 2048 stress units. A network that turns faster or carries more than its weakest part '
              'allows stalls, and the goggles name the part to blame.',
              'Stronger metals carry more: bronze 96 RPM and 4096 SU, wrought iron 128 and 8192, steel 192 and '
              '16384, black steel 256 with no load limit. The Wright\'s Gradus (a book plus any metal part) '
              'explains it.'],
     'tasks': [{'type': 'advancement', 'advancement': 'creategradus:root', 'icon': 'creategradus:bronze_shaft'}]},
    {'key': 'gradus_bronze', 'x': 8, 'y': 7, 'deps': ['gradus'],
     'title': 'Bronze Transmission',
     'desc': ['Bronze shafts come from two bronze rods, cogwheels from a shaft and an ingot, large cogwheels '
              'from a shaft and a sheet. A loaded 11x11 water wheel already needs bronze.'],
     'tasks': [{'item': 'creategradus:bronze_shaft', 'count': 4}, {'item': 'creategradus:bronze_cogwheel', 'count': 2}]},
    {'key': 'gradus_iron', 'x': 10, 'y': 8, 'deps': ['gradus_bronze', 'wrought_iron'],
     'title': 'Wrought Iron Transmission',
     'desc': ['Wrought iron parts carry 128 RPM and 8192 stress units: enough for a mill of several wheels.'],
     'tasks': [{'item': 'creategradus:wrought_iron_shaft', 'count': 4},
               {'item': 'creategradus:wrought_iron_cogwheel', 'count': 2}]},
    {'key': 'gradus_stall', 'x': 8, 'y': 8.5, 'deps': ['gradus'], 'optional': True, 'shape': 'heart',
     'title': 'Overloaded', 'desc': ['Stall a network by asking too much of its parts, then fix it.'],
     'tasks': [{'type': 'advancement', 'advancement': 'creategradus:tutorials/overload/stall_cleared',
                'icon': 'create:goggles'}]},
]}
