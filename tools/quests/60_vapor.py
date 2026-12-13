# TerraFormaRoma, by Travelboy22. Chapter: Vapor (Steam and Rail, black steel age), group "ages".
FG = 'tfc:field_guide tfc:'
SP_ENGINES = 'steampowered:bronze_steam_engine|steampowered:cast_iron_steam_engine|steampowered:steel_steam_engine'

CHAPTER = {
    'key': 'vapor', 'order': 60, 'group': 'ages', 'icon': 'create:steam_engine',
    'layout': 'auto',  # x/y computed by quest_layout.py
    'title': 'Vapor',
    'subtitle': 'Steam and rail: black steel, engines, trains and goods on the move.',
    'quests': [
        # --- Black steel ------------------------------------------------------------------------
        {'key': 'start', 'x': 0, 'y': 0, 'deps': ['ingenium.end'], 'shape': 'octagon', 'size': 1.5,
         'title': 'Weak Steel', 'guide_page': FG + 'metalworking/steel',
         'desc': ['Steel, nickel and black bronze melt together into weak steel. Weld it with pig iron and '
                  'hammer the result: black steel, the hardest metal you can make here.'],
         'tasks': [{'item': 'tfc:metal/ingot/weak_steel', 'count': 4}]},
        {'key': 'black_steel', 'x': 2, 'y': 0, 'deps': ['start'],
         'title': 'Black Steel', 'tasks': [{'item': 'tfc:metal/ingot/black_steel', 'count': 14}]},
        {'key': 'anvil', 'x': 4, 'y': 0, 'deps': ['black_steel'], 'shape': 'gear', 'size': 2.0,
         'title': 'The Black Steel Anvil', 'subtitle': 'Tier V.',
         'tasks': [{'item': 'tfc:metal/anvil/black_steel'}]},
        {'key': 'source_bucket', 'x': 4, 'y': -2, 'deps': ['anvil'], 'shape': 'heart', 'optional': True,
         'title': 'Buckets That Pour', 'guide_page': 'patchouli:liber_coloni patchouli:beginning/water',
         'desc': ['A red or blue steel bucket is the only thing in this pack that places a real water source: wooden '
                  'buckets pour flowing water, and Create\'s pipes and hose pulleys never place sources. Ponds, '
                  'mill races and fountains anywhere you like.'],
         'tasks': [{'item': 'tfc:metal/bucket/red_steel|tfc:metal/bucket/blue_steel'}]},
        # --- Steam ----------------------------------------------------------------------------------
        {'key': 'steam_engine', 'x': 4, 'y': 2, 'deps': ['black_steel'], 'shape': 'octagon',
         'title': 'The Steam Engine', 'subtitle': 'Fire, water, motion.',
         'desc': ['A black steel steam engine on a fluid tank boiler, heated by a fornax or a TFC forge '
                  'beneath and fed by your pumps, turns a shaft with more power than any river.'],
         'tasks': [{'item': 'create:steam_engine'}, {'item': 'create:fluid_tank', 'count': 4}]},
        {'key': 'boiler_heat', 'x': 6, 'y': 2, 'deps': ['steam_engine'], 'shape': 'circle',
         'title': 'Mechanic: Boilers',
         'desc': ['A boiler needs water and heat. A lit fornax gives full heat; a TFC firepit, forge or '
                  'grill under the tank gives a little. Larger tanks and more engines need more of both. '
                  'Look at the tank with goggles to see its status.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'steam_powered', 'x': 6, 'y': 4, 'deps': ['steam_engine', 'ingenium.crafter'], 'shape': 'heart', 'optional': True,
         'title': 'Heavy Engines', 'desc': ['Steam Powered\'s bronze, iron and steel engines, built around a '
                                            'Create steam engine on the mechanical crafter, drive big flywheels.'],
         'tasks': [{'item': SP_ENGINES}]},
        # --- Rails ---------------------------------------------------------------------------------
        {'key': 'railway_casing', 'x': 6, 'y': 0, 'deps': ['anvil', 'ingenium.brass_casing'],
         'title': 'Train Casing', 'desc': ['Brass casing clad in black steel sheet makes train casing: the body of every station, control and '
                                             'bogey.'],
         'tasks': [{'item': 'create:railway_casing', 'count': 8}]},
        {'key': 'track', 'x': 8, 'y': -1, 'deps': ['railway_casing'],
         'title': 'Track', 'desc': ['Smooth stone slabs and zinc nuggets, assembled by deployers and a '
                                    'press, make track. A lot of track.'],
         'tasks': [{'item': 'create:track', 'count': 64}]},
        {'key': 'station', 'x': 8, 'y': 1, 'deps': ['railway_casing'],
         'title': 'Stations', 'tasks': [{'item': 'create:track_station', 'count': 2}]},
        {'key': 'controls', 'x': 10, 'y': 0, 'deps': ['track', 'station'], 'shape': 'octagon',
         'title': 'Your First Train', 'subtitle': 'Assemble it at a station.',
         'desc': ['Put the station in assembly mode and use train casing on the highlighted track right next to it: '
                  'that makes a bogey. Build the carriage on top: a frame, train controls facing along the track away '
                  'from the station, and a seat.',
                  'A bogey only holds what is glued to it: spread super glue over the bogey and every block above it. '
                  'Then assemble it at the station. Right-click the controls and drive with W and S.'],
         'tasks': [{'item': 'create:controls'}, {'type': 'checkmark'}]},
        {'key': 'schedule', 'x': 12, 'y': 0, 'deps': ['controls'],
         'title': 'Timetables', 'desc': ['A schedule tells a train where to go and when to leave: wait for '
                                         'cargo, then go. A train with a schedule needs no driver.'],
         'tasks': [{'item': 'create:schedule'}]},
        {'key': 'signals', 'x': 12, 'y': 2, 'deps': ['controls'], 'shape': 'heart', 'optional': True,
         'title': 'Signals', 'desc': ['Signals divide the line into sections so many trains share it.'],
         'tasks': [{'item': 'create:track_signal', 'count': 4}]},
        {'key': 'snr', 'x': 10, 'y': 2, 'deps': ['controls'], 'shape': 'heart', 'optional': True,
         'title': 'Steam \'n\' Rails', 'desc': ['Locometal, smokestacks, semaphores and conductors: make '
                                                'your trains look like steam trains.'],
         'tasks': [{'item': 'railways:semaphore|railways:smokestack_long|railways:smokestack_coalburner_brass|'
                            'railways:black_conductor_cap|railways:black_locometal_boiler'}]},
        # --- Goods on the move -----------------------------------------------------------------------
        {'key': 'packager', 'x': 12, 'y': 4, 'deps': ['schedule'],
         'title': 'Packages', 'subtitle': 'Goods with an address.',
         'desc': ['A packager boxes items into a cardboard package with an address. Postboxes at stations load and '
                  'unload packages onto trains that stop there: mail and freight by rail.'],
         'tasks': [{'item': 'create:packager', 'count': 2}, {'item': 'create:white_postbox', 'count': 2}]},
        {'key': 'stock', 'x': 14, 'y': 4, 'deps': ['packager'],
         'title': 'Stock Keeping', 'desc': ['A stock link joins packagers into a network; a stock ticker '
                                            'shows what the network holds and sends out orders.'],
         'tasks': [{'item': 'create:stock_link'}, {'item': 'create:stock_ticker'}]},
        {'key': 'delivery', 'x': 14, 'y': 2, 'deps': ['packager', 'schedule'], 'shape': 'octagon',
         'title': 'The First Delivery',
         'desc': ['Send a package of goods from one station to another by scheduled train. Hand in a '
                  'package: proof that your province trades.'],
         'tasks': [{'item': '#create:packages'}]},
        # --- Capstone ----------------------------------------------------------------------------------
        {'key': 'end', 'x': 16, 'y': 2, 'deps': ['delivery', 'anvil', 'agricultura.end'], 'shape': 'gear', 'size': 2.0,
         'title': 'The Governor Has Seen Your Trains',
         'subtitle': 'A letter arrives.',
         'desc': ['"Your roads are straight, your fields full, your trains on time. Rome would like a word. '
                  'Bring me proof of all you have built, and I will grant you a charter to found a horreum: '
                  'a warehouse worthy of a province."',
                  'The Horreum chapter is open.'],
         'tasks': [{'type': 'checkmark'}]},
    ],
}
