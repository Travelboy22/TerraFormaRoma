# TerraFormaRoma, by Travelboy22. Ingenium quests for Create: Millrace and Vanilla Railways' trains.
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
    {'key': 'rail_loco', 'x': 0, 'y': 13, 'deps': ['steel', 'pipes', 'ferrum.rail_station'],
     'shape': 'octagon', 'title': 'The Iron Horse', 'subtitle': 'Steel, fire and a boiler on wheels.',
     'desc': ['The steam locomotive is a steel boiler on a minecart frame. Place it on a straight rail and put '
              'a coal tender right behind it: they couple by themselves. It burns charcoal, coal or any furnace '
              'fuel, first from its firebox, then from the tender, which hoppers can fill.',
              'Right-click the cab to drive: W to speed up, S to brake or reverse, A and D to pick the way at the '
              'next junction. Give it a schedule and it drives itself between your stations, stopping for '
              'signals.',
              "Create's own trains come later, in Vapor: any length and shape, on their own track."],
     'tasks': [{'item': 'vanillarailways:steam_locomotive'}, {'item': 'vanillarailways:coal_tender'}]},
    {'key': 'rail_built', 'x': 2, 'y': 13, 'deps': ['rail_loco', 'electron_tube'], 'optional': True,
     'shape': 'heart', 'title': 'Home Built',
     'desc': ['Lay train frames on plain straight rails and build up to two blocks high on each. Put the train '
              'controls on a frame, facing the way to go, and right-click them: it all becomes one train, which '
              'needs no fuel. Chests and barrels keep their goods; stairs and slabs are seats.',
              'Sneak and right-click it with an empty hand to take it apart again.'],
     'tasks': [{'item': 'vanillarailways:train_frame', 'count': 4}, {'item': 'vanillarailways:train_controls'}]},
]}
