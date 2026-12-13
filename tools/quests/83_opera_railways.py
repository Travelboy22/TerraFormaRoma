# TerraFormaRoma, by Travelboy22. Chapter: Traveler's Railways (group "opera"): railways on plain minecart track.
# Carts, stations and signals come in Ferrum; locomotives (steel) and home-built trains (electron tube) in Ingenium.
GUIDE = 'patchouli:liber_coloni patchouli:railways/'

CHAPTER = {
    'key': 'railways', 'order': 83, 'group': 'opera', 'icon': 'travelersrailways:steam_locomotive',
    'title': 'Traveler\'s Railways', 'subtitle': 'From the rutway to the iron horse.',
    'quests': [
        {'key': 'rail', 'x': 0, 'y': 0, 'deps': ['ferrum.via_romana'], 'shape': 'octagon',
         'title': 'Rutways', 'subtitle': 'From the road to the rail.',
         'desc': ['Greek and Roman carts ran in grooves cut into stone roads. Iron rails and minecarts are the next '
                  'step: bulk goods between your mine, your smithy and your farm.',
                  'Traveler\'s Railways, Travelboy22\'s own mod, turns minecart lines into proper railways.'],
         'guide_page': GUIDE + 'overview',
         'tasks': [{'item': 'minecraft:rail', 'count': 32}, {'item': 'minecraft:minecart'}]},
        {'key': 'handbook', 'x': 0, 'y': 2, 'deps': ['rail'], 'optional': True, 'shape': 'heart',
         'title': 'The Railway Handbook', 'desc': ['A book and any sign or signal from the mod. It explains every '
                                                   'piece, and some of its pages unlock as you go.'],
         'tasks': [{'item': 'book:travelersrailways:railway_handbook'}]},
        {'key': 'station', 'x': 2, 'y': 0, 'deps': ['rail'],
         'title': 'Stations', 'desc': ['Hold a station sign and right-click a straight rail; right-click the station '
                                       'rail to name it. Use a train schedule in the air to list stops, each with what '
                                       'to wait for, then use it on a cart.'],
         'guide_page': GUIDE + 'stations',
         'tasks': [{'item': 'travelersrailways:station_sign', 'count': 2}, {'item': 'travelersrailways:schedule'}]},
        {'key': 'route', 'x': 4, 'y': 0, 'deps': ['station'],
         'title': 'A Line That Runs Itself',
         'desc': ['Lay a loop with two named stations and give a cart a schedule between them: it stops, waits and '
                  'goes on by itself. Scheduled trains only drive forwards, so every line ends in a loop. Tick this '
                  'when it runs.'],
         'tasks': [{'type': 'checkmark', 'icon': 'travelersrailways:schedule'}]},
        {'key': 'board', 'x': 2, 'y': -2, 'deps': ['station'], 'optional': True, 'shape': 'heart',
         'title': 'The Station Board',
         'desc': ['A framed chalkboard of planks and black dye. It shows the nearest station, the trains on its line '
                  'and where each is heading. Boards side by side join into one, up to three by three.'],
         'tasks': [{'item': 'travelersrailways:station_board'}]},
        {'key': 'named', 'x': 6, 'y': -2, 'deps': ['route'], 'optional': True, 'shape': 'heart',
         'title': 'A Train With a Name',
         'desc': ['Use a renamed name tag on any car to name its train. The name shows while you drive and on station '
                  'boards. Tick this when your first train has a name.'],
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:name_tag'}]},
        {'key': 'junction', 'x': 4, 'y': -2, 'deps': ['station'],
         'title': 'Junctions', 'desc': ['A junction sign where three or four tracks meet sends each scheduled train '
                                        'the shortest way to its next stop.'],
         'tasks': [{'item': 'travelersrailways:junction_sign'}]},
        {'key': 'signals', 'x': 4, 'y': 2, 'deps': ['station'],
         'title': 'Block Signals', 'desc': ['A block signal lets a train in only if the section ahead is empty, so two '
                                            'trains never meet. Use two on single track, one each way.'],
         'guide_page': GUIDE + 'signals',
         'tasks': [{'item': 'travelersrailways:signal_sign', 'count': 2}]},
        {'key': 'path_signals', 'x': 6, 'y': 2, 'deps': ['signals'], 'optional': True,
         'title': 'Path Signals', 'desc': ['A path signal reserves only the rails a train will use, so trains may '
                                           'cross a junction together when their paths don\'t meet. A one-way path '
                                           'signal is never passed from behind.'],
         'tasks': [{'item': 'travelersrailways:path_signal'}, {'item': 'travelersrailways:oneway_path_signal'}]},
        {'key': 'pre_signals', 'x': 8, 'y': 2, 'deps': ['signals'], 'optional': True, 'shape': 'heart',
         'title': 'A Busy Station',
         'desc': ['Entry, exit and combo pre-signals send trains only to free platforms: an entry signal before the '
                  'junctions, an exit signal at each platform start, a block signal at each platform end.'],
         'tasks': [{'item': 'travelersrailways:entry_signal'}, {'item': 'travelersrailways:exit_signal'},
                   {'item': 'travelersrailways:combo_signal'}]},
        {'key': 'stock', 'x': 6, 'y': 0, 'deps': ['route'],
         'title': 'Rolling Stock', 'subtitle': 'Wagons waiting for an engine.',
         'desc': ['A cargo wagon holds 27 stacks, and hoppers above and below the track load and unload it. A passenger '
                  'coach seats one rider. Placed against another car they couple to it, and a coupler joins two trains.',
                  'They only move when coupled to an engine: a steam locomotive, or a train you build with train '
                  'controls.'],
         'tasks': [{'item': 'travelersrailways:cargo_wagon'}, {'item': 'travelersrailways:passenger_coach'},
                   {'item': 'travelersrailways:coupler'}]},
        {'key': 'loco', 'x': 8, 'y': 0, 'deps': ['stock', 'ingenium.steel', 'ingenium.pipes'], 'shape': 'octagon',
         'title': 'The Iron Horse', 'subtitle': 'Steel, fire and a boiler on wheels.',
         'desc': ['The steam locomotive is a steel boiler on a minecart frame. Place it on a straight rail and put a '
                  'coal tender right behind it: they couple by themselves. It burns charcoal, coal, TFC bituminous '
                  'coal and lignite, first from its firebox, then from the tender, which hoppers can fill.',
                  'Right-click the cab to drive: W to speed up, S to brake or reverse, A and D to pick the way at the '
                  'next junction.'],
         'guide_page': GUIDE + 'trains',
         'tasks': [{'item': 'travelersrailways:steam_locomotive'}, {'item': 'travelersrailways:coal_tender'}]},
        {'key': 'freight', 'x': 10, 'y': 0, 'deps': ['loco'], 'shape': 'gear',
         'title': 'The Freight Line',
         'desc': ['A locomotive, tender and cargo wagons on a schedule: "Mine" waits until the cargo is full, "Depot" '
                  'until it is empty, with hoppers under both stations. Tick this when goods travel by themselves.'],
         'tasks': [{'type': 'checkmark', 'icon': 'travelersrailways:cargo_wagon'}]},
        {'key': 'built', 'x': 10, 'y': -2, 'deps': ['loco', 'ingenium.electron_tube'], 'optional': True,
         'shape': 'heart', 'title': 'Home Built',
         'desc': ['Lay train frames on plain straight rails and build on them, up to three blocks high. Put the train '
                  'controls on a frame, facing the way to go, and right-click them: it all becomes one train, which '
                  'needs no fuel. Chests and barrels keep their goods; stairs and slabs are seats.',
                  'A car can be a T: one block on the frame, then up to two rows of three above it, reaching one block '
                  'out on each side. Leave room beside the track.'],
         'tasks': [{'item': 'travelersrailways:train_frame', 'count': 4}, {'item': 'travelersrailways:train_controls'}]},
        {'key': 'curves', 'x': 2, 'y': 2, 'deps': ['rail'], 'optional': True, 'shape': 'heart',
         'title': 'Curves and Slopes',
         'desc': ['Hold rails and right-click the open end of a straight line, aim where the track should arrive, '
                  'and right-click again. A green preview shows the length and the rails it costs; red says why '
                  'not. Left-click cancels. Plain rail curves no tighter than radius 7 and climbs at most 1 in 2. '
                  'To carry on from the end of a curve, sneak and right-click it with rails.',
                  'Tick this when your first curve is laid.'],
         'guide_page': GUIDE + 'signals',
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:rail'}]},
        {'key': 'liveries', 'x': 8, 'y': -2, 'deps': ['loco'], 'optional': True, 'shape': 'heart',
         'title': 'Liveries',
         'desc': ['Craft a passenger coach with a dye for cushions of that colour, with planks for panels of that '
                  'wood, or with shears for bare benches. Craft a steam locomotive with an exposed, weathered or '
                  'oxidized copper block for a boiler of that copper; a plain copper block turns it back. Copper blocks are '
                  'nine copper ingots, and weather when left out in the world.',
                  'Vehicles keep their look when picked up. Tick this when a train wears your colours.'],
         'guide_page': GUIDE + 'trains',
         'tasks': [{'type': 'checkmark', 'icon': 'travelersrailways:passenger_coach'}]},
    ],
}
