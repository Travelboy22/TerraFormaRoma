# TerraFormaRoma, by Travelboy22. Ferrum quests for Travelboy22's own mods: Create: Millrace (big water
# wheels) and Vanilla Railways (minecart networks with stations, signals and junctions; its locomotives and
# home-built trains are in Ingenium).
MILL_SPIN = ('A big wheel needs water along its bottom edge and moving water (a waterfall) down ONE side. '
             'The side sets the direction; water down both sides stops it. A river running past does not '
             'count. Fresh, salt and spring water all work. Engineer\'s Goggles show what it still needs.')

EXTEND = {'chapter': 'ferrum', 'quests': [
    {'key': 'mill_7x7', 'x': 0, 'y': 11, 'deps': ['water_wheel'],
     'title': 'The Millrace', 'subtitle': 'The mills of Barbegal.',
     'desc': ['Create: Millrace adds water wheels of 7, 9 and 11 blocks. Bigger wheels turn slower but carry '
              'far more load: a wooden 7x7 gives 1152 stress units.', MILL_SPIN,
              'The Millwright\'s Handbook (a book plus a big wheel) explains it all.'],
     'tasks': [{'item': 'createmillrace:water_wheel_7x7'}]},
    {'key': 'mill_9x9', 'x': 2, 'y': 11, 'deps': ['mill_7x7'], 'optional': True,
     'title': 'Going Bigger', 'desc': ['A 9x9 wheel, rimmed with wrought iron sheets.'],
     'tasks': [{'item': 'createmillrace:water_wheel_9x9'}]},
    {'key': 'rail', 'x': 4, 'y': 11, 'deps': ['via_romana'],
     'title': 'Rutways', 'subtitle': 'From the road to the rail.',
     'desc': ['Greek and Roman carts ran in grooves cut into stone roads. Iron rails and minecarts are the '
              'next step: bulk goods between your mine, your smithy and your farm.',
              'Vanilla Railways turns minecart lines into proper railways. The Railway Handbook (a book plus a '
              'station sign) explains it all.'],
     'tasks': [{'item': 'minecraft:rail', 'count': 32}, {'item': 'minecraft:minecart'}]},
    {'key': 'rail_station', 'x': 6, 'y': 11, 'deps': ['rail'],
     'title': 'Stations', 'desc': ['A station sign beside a straight rail makes a stop. Name it, and carts '
                                   'with a schedule halt there.'],
     'tasks': [{'item': 'vanillarailways:station_sign', 'count': 2}, {'item': 'vanillarailways:schedule'}]},
    {'key': 'rail_signals', 'x': 8, 'y': 11, 'deps': ['rail_station'], 'optional': True,
     'title': 'Signals', 'desc': ['Signals split a line into blocks so that two trains never meet. Path '
                                  'signals let trains share a junction safely.'],
     'tasks': [{'item': 'vanillarailways:signal_sign', 'count': 2},
               {'item': 'vanillarailways:path_signal'}]},
    {'key': 'rail_junction', 'x': 10, 'y': 11, 'deps': ['rail_station'], 'optional': True,
     'title': 'Junctions', 'desc': ['A junction sign sends each train the way its schedule says. Trains '
                                    'cannot reverse, so end each line in a loop.'],
     'tasks': [{'item': 'vanillarailways:junction_sign'}]},
    {'key': 'rail_stock', 'x': 6, 'y': 13, 'deps': ['rail_station'], 'optional': True, 'shape': 'heart',
     'title': 'Rolling Stock', 'subtitle': 'Wagons waiting for an engine.',
     'desc': ['A cargo wagon holds 27 stacks, and hoppers above and below the track load and unload it. A '
              'passenger coach seats one rider. Place them on a straight rail; placed against another car, they '
              'couple to it, and a coupler joins two trains.',
              'They only move behind a locomotive, and that needs steel (Ingenium). Until then, carts run your '
              'lines.'],
     'tasks': [{'item': 'vanillarailways:cargo_wagon'}, {'item': 'vanillarailways:passenger_coach'},
               {'item': 'vanillarailways:coupler'}]},
]}
