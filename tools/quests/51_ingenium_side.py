# TerraFormaRoma, by Travelboy22. Side quests for Ingenium. Optional, heart-shaped.
EXTEND = {'chapter': 'ingenium', 'quests': [
    {'key': 'side_belt', 'x': 0, 'y': 11, 'deps': ['ferrum.end'], 'shape': 'heart', 'optional': True,
     'title': 'Belts', 'desc': ['Conveyor belts (max 5 blocks in this pack) move goods between your machines.'],
     'tasks': [{'item': 'create:belt_connector', 'count': 4}]},
    {'key': 'side_fan', 'x': 2, 'y': 11, 'deps': ['brass_casing'], 'shape': 'heart', 'optional': True,
     'title': 'Fans', 'desc': ['An encased fan blowing through water washes, through fire smokes, through lava smelts.'],
     'tasks': [{'item': 'create:encased_fan'}]},
    {'key': 'side_vault', 'x': 4, 'y': 11, 'deps': ['steel_anvil'], 'shape': 'heart', 'optional': True,
     'title': 'The Strongroom', 'desc': ['An item vault holds a lot in a small space, and later joins the Horreum.'],
     'tasks': [{'item': 'create:item_vault', 'count': 2}]},
    {'key': 'side_chute', 'x': 6, 'y': 11, 'deps': ['brass'], 'shape': 'heart', 'optional': True,
     'title': 'Chutes and Funnels', 'desc': ['Gravity is free power: chutes drop items down, funnels sort them.'],
     'tasks': [{'item': 'create:chute', 'count': 4}, {'item': 'create:andesite_funnel|create:brass_funnel', 'count': 2}]},
]}
