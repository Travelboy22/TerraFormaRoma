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
    # Firma Medica (Travelboy22), added 2026-12-11: Medicina row
    {'key': 'side_willow_bark', 'x': 0, 'y': 11, 'deps': ['start'], 'shape': 'heart', 'optional': True,
     'title': 'Willow Bark', 'subtitle': 'Medicina begins in the woods.',
     'guide_page': 'tfc:field_guide tfc:firmamedica/medicus',
     'desc': ['Use a knife on a willow log to cut its bark. Grind the bark on the quern; boil three ground bark in '
              'a pot of water for a willow decoction against aches. Drink it from a jug.',
              'Wild mint and lavender grow by climate; dry them on a drying mat. Look in the Medicina category of '
              'the field guide for every remedy.'],
     'tasks': [{'item': 'firmamedica:willow_bark', 'count': 3}, {'item': 'firmamedica:willow_bark_powder', 'count': 3}]},
    {'key': 'side_salve', 'x': 2, 'y': 11, 'deps': ['side_willow_bark', 'olive_oil'], 'shape': 'heart',
     'optional': True, 'title': 'Salve and Poultice',
     'desc': ['Olive oil, beeswax, honey and wound herbs cooked in a pot make wound salve; cloth, herbs and honey '
              'make a poultice. Both mend wounds over time, on you or on an animal.'],
     'tasks': [{'item': 'firmamedica:wound_salve|firmamedica:herb_poultice', 'title': 'Wound salve or a poultice'}]},
    {'key': 'side_unguentarium', 'x': 4, 'y': 11, 'deps': ['side_willow_bark'], 'shape': 'heart',
     'optional': True, 'title': 'The Unguentarium', 'subtitle': 'A little flask for oils.',
     'desc': ['Knap clay into an unguentarium and fire it. It holds lavender or myrrh oil, made in a sealed barrel '
              'of olive oil, and anoints you or another creature.',
              'Myrrh and frankincense are tree resins. Right-click an acacia log with a knife for myrrh, or a kapok '
              'log for frankincense: the log is stripped, and where the yearly average is 15 °C or more it '
              'sometimes gives a resin. Here are a few to start with.'],
     'tasks': [{'item': 'firmamedica:unguentarium'}],
     'rewards': [{'item': 'firmamedica:myrrh', 'count': 2}, {'item': 'firmamedica:frankincense', 'count': 2}]},
    {'key': 'side_theriac', 'x': 6, 'y': 11, 'deps': ['side_unguentarium', 'wine'], 'shape': 'heart',
     'optional': True, 'title': 'Theriac', 'subtitle': 'The cure for everything.',
     'desc': ['Ground myrrh and frankincense, honey and a herb, cooked in a pot of wine: the famous theriac of '
              'Roman physicians, against poison and hunger. Grind the resins on the quern.'],
     'tasks': [{'item': 'firmamedica:myrrh_powder'}, {'item': 'firmamedica:frankincense_powder'}]},
]}
