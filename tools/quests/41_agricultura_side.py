# TerraFormaRoma, by Travelboy22. Side quests for Agricultura. Optional, heart-shaped.
CLOTHING = ('textile:linen_chestplate|textile:linen_leggings|textile:linen_helmet|textile:cotton_chestplate|'
            'textile:cotton_leggings|textile:wool_scarf|textile:silk_scarf|textile:cotton_scarf')
FUR = ('textile:bison_fur|textile:black_bear_fur|textile:caribou_fur|textile:cougar_fur|textile:direwolf_fur|'
       'textile:grizzly_bear_fur|textile:lion_fur|textile:panther_fur|textile:polar_bear_fur|textile:sabertooth_fur|'
       'textile:tiger_fur')

EXTEND = {'chapter': 'agricultura', 'quests': [
    {'key': 'side_flax', 'x': 0, 'y': 9, 'deps': ['start'], 'shape': 'heart', 'optional': True,
     'title': 'Flax and Linen', 'subtitle': 'The tunic of the Mediterranean.',
     'desc': ['Flax (TFC Textile) gives fibre for linen: light, cool clothing for hot summers. Wool keeps you '
              'warm; linen keeps you cool. Cold Sweat counts both.'],
     'tasks': [{'item': 'textile:flax_fiber|textile:flax', 'count': 8}, {'item': 'textile:linen_cloth'}]},
    {'key': 'side_clothes', 'x': 2, 'y': 9, 'deps': ['side_flax', 'wool'], 'any_dep': True, 'shape': 'heart', 'optional': True,
     'title': 'Tunica and Palla', 'desc': ['Make a set of clothes for the season ahead.'],
     'tasks': [{'item': CLOTHING, 'title': 'Linen, cotton or scarves', 'count': 2}]},
    {'key': 'side_furs', 'x': 4, 'y': 9, 'deps': ['side_clothes'], 'shape': 'heart', 'optional': True,
     'title': 'Furs for the North', 'desc': ['Hunted fur makes the warmest clothing, for expeditions into the cold.'],
     'tasks': [{'item': FUR, 'title': 'Any fur'}]},
    {'key': 'side_grill', 'x': 6, 'y': 9, 'deps': ['oven'], 'shape': 'heart', 'optional': True,
     'title': 'The Cast Iron Grill', 'desc': ['A smaller grill of cast iron: works over a firepit, and as an oven '
                                              'appliance in Firmalife.'],
     'tasks': [{'item': 'castirongrill:cast_iron_grill'}]},
    {'key': 'side_minerals', 'x': 8, 'y': 9, 'deps': ['fertiliser'], 'shape': 'heart', 'optional': True,
     'title': 'Volcanic Soil', 'subtitle': 'The gifts of Vesuvius.',
     'desc': ['Around volcanoes and hot springs, TFC Volcanoes deposits minerals: saltpeter, salt, brimstone and '
              'more. Several can be ground into fertiliser. Mind the eruptions.'],
     'tasks': [{'item': 'tfcvolcanoes:mineral/saltpeter|tfcvolcanoes:mineral/salt|tfcvolcanoes:mineral/brimstone|'
                        'tfcvolcanoes:mineral/apatite'}]},
    {'key': 'side_preserves', 'x': 10, 'y': 9, 'deps': ['jars', 'popina.aspic'], 'any_dep': True, 'shape': 'heart', 'optional': True,
     'title': 'A Larder for the Winter', 'desc': ['Fill a chest with food that keeps: jams, aspics, dried and salted things. Hand in four sealed jars.'],
     'tasks': [{'item': '#tfc:foods/sealed_preserves', 'count': 4}]},
]}
