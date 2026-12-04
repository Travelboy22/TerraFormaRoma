# TerraFormaRoma, by Travelboy22. Side quests for Vapor. Optional, heart-shaped.
EXTEND = {'chapter': 'vapor', 'quests': [
    {'key': 'side_doors', 'x': 10, 'y': 6, 'deps': ['controls'], 'shape': 'heart', 'optional': True,
     'title': 'Passenger Cars', 'desc': ['Train doors and seats: a carriage for travellers between your towns.'],
     'tasks': [{'item': 'create:train_door', 'count': 2}, {'item': '#create:seats', 'count': 4}]},
    {'key': 'side_board', 'x': 12, 'y': 6, 'deps': ['schedule'], 'shape': 'heart', 'optional': True,
     'title': 'Departure Board', 'desc': ['A display board at the station shows when the next train arrives.'],
     'tasks': [{'item': 'create:display_board', 'count': 4}, {'item': 'create:display_link'}]},
    {'key': 'side_frogport', 'x': 14, 'y': 6, 'deps': ['packager'], 'shape': 'heart', 'optional': True,
     'title': 'Chain Conveyors', 'desc': ['Chain conveyors and frogports carry packages around a town without '
                                          'rails: the last mile of your logistics.'],
     'tasks': [{'item': 'create:chain_conveyor', 'count': 2}, {'item': 'create:package_frogport'}]},
]}
