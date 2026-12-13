# TerraFormaRoma, by Travelboy22. Firma Fulcra (Travelboy22's mine supports): the steel truss and Roman concrete, Ingenium.
FG = 'tfc:field_guide tfc:'
FF = FG + 'firmafulcra/'

EXTEND = {'chapter': 'ingenium', 'quests': [
    {'key': 'fulcra_truss', 'deps': ['steel', 'ferrum.fulcra_girder'], 'shape': 'heart', 'optional': True,
     'title': 'The Steel Truss', 'guide_page': FF + 'steel_truss',
     'desc': ['Steel double sheets make trusses, steel double ingots make truss shoes. Posts six high, spans of '
              'nine, or thirteen with a shoe on each post. A truss holds 3 up, 3 down and 8 around: room for a '
              'great hall underground.'],
     'tasks': [{'item': 'firmafulcra:steel_truss', 'count': 4}, {'item': 'firmafulcra:steel_truss_shoe', 'count': 2}]},
    {'key': 'fulcra_concrete', 'deps': ['steel'], 'shape': 'heart', 'optional': True,
     'title': 'Opus Caementicium', 'subtitle': 'Roman concrete.', 'guide_page': FF + 'roman_concrete',
     'desc': ['Mortar, lime, sand and wood ash make dry concrete mix. Stir it into a barrel of water (250 mB per '
              'mix), carry the concrete in a wooden bucket and pour it into lumber formwork. After a day it cures '
              'into a vault that needs no posts at all and holds 4 up, 2 down and 6 around. Tick this off once a '
              'vault has cured.',
              'A vault is for keeps: breaking it leaves nothing.'],
     'tasks': [{'item': 'firmafulcra:concrete_mix', 'count': 4}, {'item': 'firmafulcra:formwork', 'count': 4},
               {'type': 'checkmark', 'icon': 'firmafulcra:roman_concrete_bucket'}]},
]}
