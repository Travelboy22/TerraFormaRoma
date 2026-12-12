# TerraFormaRoma, by Travelboy22. Liber Coloni, category: Traveler's Railways.
CATEGORY = {
    'key': 'railways', 'name': 'Traveler\'s Railways', 'icon': 'travelersrailways:station_sign',
    'description': 'Travelboy22\'s railways on ordinary minecart track: stations, schedules, signals and steam trains.',
    'entries': [
        {'key': 'overview', 'name': 'Railways on Plain Rails', 'icon': 'travelersrailways:station_sign', 'pages': [
            {'title': 'Traveler\'s Railways',
             'text': 'Ordinary minecart track becomes a working railway: named stations, timetables, junctions that '
                     'switch themselves, semaphore signals, curves and slopes, and trains of its own.$(br2)Carts, '
                     'stations and signals come in the $(thing)Iron Age$(); locomotives in $(thing)Ingenium$(). '
                     'Create trains remain the big step up in Vapor.'},
            {'title': 'The Railway Handbook',
             'text': 'A book and any Traveler\'s Railways sign or signal. It explains everything here in more depth, and '
                     'some pages unlock as you go. Iron in its recipes can be any iron, TFC wrought iron included.'},
        ]},
        {'key': 'stations', 'name': 'Stations and Schedules', 'icon': 'travelersrailways:schedule', 'pages': [
            {'title': 'A First Line',
             'text': 'Lay a $(thing)loop$() of rails. Hold a $(item)Station Sign$() and right-click a straight rail; '
                     'right-click the station rail to name it. Use a $(item)Train Schedule$() in the air to add stops '
                     'in order, each with wait conditions, then use it on any cart of a train.'},
            {'title': 'Wait Conditions',
             'text': 'A set time, cargo full, cargo empty, cargo idle, redstone, or another station busy or free. A '
                     'stop leaves when $(thing)all$() its conditions are true; a stop with none is passed through. '
                     '"Platform*" goes to the nearest free matching platform.$(br2)Example: "Mine" waits for cargo '
                     'full, "Depot" for cargo empty, with hoppers under the tracks.'},
            {'title': 'Junctions',
             'text': 'A $(item)Junction Sign$() goes where 3 or 4 tracks meet. Scheduled trains are switched toward '
                     'the shortest route to their next stop; carts without a schedule go straight on, or turn when '
                     'the junction is powered. Scheduled trains only drive forwards, so end every line in a loop.'},
            {'spotlight': 'travelersrailways:station_board', 'title': 'Station Boards',
             'text': 'Planks and black dye. A board shows the nearest station, the trains on its line and where each '
                     'is heading. Boards side by side join into one, up to three by three.'},
            {'title': 'Naming Trains',
             'text': 'Use a renamed $(item)name tag$() on any car to name its train. The name shows while you drive '
                     'and on station boards, and stays when trains are coupled or split.'},
        ]},
        {'key': 'signals', 'name': 'Signals and Curves', 'icon': 'travelersrailways:signal_sign', 'pages': [
            {'title': 'Semaphores',
             'text': 'A level arm means stop, a lowered arm clear. Place a signal looking the way trains travel.'
                     '$(li)$(thing)Block signal$(): lets a train in only if the section ahead is empty.'
                     '$(li)$(thing)Entry, exit and combo signals$(): for stations with several platforms.'
                     '$(li)$(thing)Path signals$(): reserve only the rails a train will use.'},
            {'title': 'Curves and Slopes',
             'text': 'Hold rails and right-click the open end of a straight line, aim where the track should arrive, '
                     'and right-click again. A green preview shows the length and rail cost; red says why not. '
                     'Plain rail: radius at least 7, slopes up to 1 in 2. Sneak and right-click a curve\'s end to '
                     'carry on from it. Signs go on the straight rails between curves.'},
            {'title': 'Signs in Every Wood',
             'text': 'Signs take the wood of their planks or sign. TFC planks named like a vanilla wood (oak, birch '
                     'and so on) give that wood; TFC-only woods give spruce. Re-craft a sign with one plank to change '
                     'it. Exit and combo signals use pink dye.'},
        ]},
        {'key': 'trains', 'name': 'Steam Trains', 'icon': 'travelersrailways:steam_locomotive', 'pages': [
            {'spotlight': 'travelersrailways:steam_locomotive', 'title': 'The Iron Horse',
             'text': 'In this pack the locomotive is a steel-age machine: steel sheets around a Create fluid tank for '
                     'a boiler, with iron bars and two minecarts.'},
            {'title': 'Fuel, Including TFC Coal',
             'text': 'Place the $(item)coal tender$() directly behind the locomotive and they couple. The locomotive '
                     'burns coal, charcoal or any furnace fuel, and also TFC $(item)bituminous coal$() and '
                     '$(item)lignite$(). It takes fuel from its firebox, then the tender; hoppers can fill a tender.'},
            {'crafting': 'travelersrailways:steam_locomotive', 'output': 'travelersrailways:steam_locomotive',
             'web': 'Iron bars in the top right; a row of $(item)steel sheet$(), Create $(item)fluid tank$(), steel '
                    'sheet; then minecart, steel sheet, minecart.'},
            {'title': 'Driving',
             'text': 'Right-click the cab. $(item)W$() speeds up, $(item)S$() brakes (hold it while stopped to '
                     'reverse), $(item)A$() and $(item)D$() pick the branch at the next junction. Speed and fuel show '
                     'above the hotbar. Driving pauses a schedule.'},
            {'title': 'Wagons and Coaches',
             'text': 'A $(thing)cargo wagon$() holds 27 stacks; hoppers above and below the track load and unload '
                     'it. A $(thing)passenger coach$() seats one. The $(thing)coupler$() joins two trains whose ends '
                     'are within 2 rails. Hit a car a few times to pick it up.'},
            {'title': 'Home-Built Trains',
             'text': 'Lay $(item)Train Frames$() on straight rails and build on them. Put $(item)Train Controls$() on a '
                     'frame and right-click: it becomes a train that needs no fuel. Chests keep their items; stairs '
                     'and slabs are seats. In this pack the controls need an electron tube, so they come in Ingenium.'},
            {'title': 'Wide and Tall Cars',
             'text': 'A car can be a T: one block on the frame, then up to two rows of three above it, reaching one '
                     'block out on each side of the track. Side blocks start two blocks above the rail, so they pass '
                     'over signals and station signs, but not walls.'},
            {'title': 'Storage on Board',
             'text': 'Every chest and barrel on a built car keeps its own goods; right-click one to open just that one, '
                     'and hoppers reach them all. A cauldron on board takes and gives water.'},
            {'title': 'Liveries',
             'text': 'Craft a $(item)passenger coach$() with a dye (cushions), planks (panels and roof) or shears (bare '
                     'benches; the shears stay). Craft a $(item)steam locomotive$() with an exposed, weathered or '
                     'oxidized copper block for a boiler of that copper; plain copper turns it back. A copper block is nine '
                     'copper ingots and weathers in the open. Vehicles keep '
                     'their look when picked up.'},
        ]},
    ],
}
