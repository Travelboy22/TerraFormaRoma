# TerraFormaRoma, by Travelboy22. Ingenium quests for Create: Millrace.
EXTEND = {'chapter': 'ingenium', 'quests': [
    {'key': 'mill_bearing', 'x': 8, 'y': 11, 'deps': ['windmill', 'ferrum.mill_7x7'],
     'optional': True, 'title': 'Your Own Wheel',
     'desc': ['The Water Wheel Bearing turns a wheel you build yourself, block by block, like a windmill '
              'bearing. Build it from any blocks you like, assemble it, and set it in the water.'],
     'tasks': [{'item': 'createmillrace:water_wheel_bearing'}]},
    {'key': 'mill_11x11', 'x': 10, 'y': 11, 'deps': ['steel', 'ferrum.mill_9x9'],
     'optional': True, 'title': 'The Great Wheel',
     'desc': ['An 11x11 wheel on a steel frame: 3200 stress units from one river, before you ever burn '
              'coal. Brass or industrial iron fittings make any big wheel stronger still.'],
     'tasks': [{'item': 'createmillrace:water_wheel_11x11'}]},
]}
