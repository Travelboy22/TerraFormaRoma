# TerraFormaRoma, by Travelboy22. Liber Coloni, category: Starting Out.
CATEGORY = {
    'key': 'beginning', 'name': 'Starting Out', 'icon': 'minecraft:compass',
    'description': 'Choosing where you start, the climate, staying warm, water, and the anvil helper.',
    'entries': [
        {'key': 'spawn', 'name': 'Where You Start', 'icon': 'minecraft:compass', 'pages': [
            {'title': 'Terra Natalis',
             'text': 'Your birthplace matters in TFC. On the $(thing)Create World$() screen, open the $(item)Game$() '
                     'tab and press the $(item)Spawn$() button to pick the climate you start in. The tooltip shows '
                     'its difficulty, yearly temperature and rainfall.$(br2)This comes from $(thing)Terra Natalis$(), '
                     'Travelboy22\'s own mod.'},
            {'title': 'The Choices',
             'text': '$(li)$(thing)Latium$() (default, normal): mild, four real seasons, 12 to 20 °C. Recommended for '
                     'new players.$(li)$(thing)Aethiopia$() (easy): tropical, hot and wet, food is easy; heat is the '
                     'danger.$(li)$(thing)Aegyptus$() (hard): desert, little water, plenty of clay and sand.'},
            {'text': '$(li)$(thing)Germania$() (hard): cold forests, long winters. Warm clothes, fire and a full '
                     'larder needed.$(li)$(thing)Thule$() (extreme): the frozen edge of the world, for TFC veterans.'
                     '$(li)$(thing)Fortuna$(): TFC\'s own spawn, wherever the world puts you.'},
            {'title': 'How It Finds You a Home',
             'text': 'The world looks for land whose yearly climate fits your choice, on gentle open ground (plains, '
                     'rolling hills, river valleys), on the mainland and never on a volcano or island, preferring a '
                     'spot near a river or the coast. If nothing fits, TFC chooses.$(br2)$(item)/terranatalis info$() '
                     'tells you what your world got; $(item)/terranatalis climate$() reads the climate here.'},
        ]},
        {'key': 'climate', 'name': 'Climate and Latitude', 'icon': 'tfc:thermometer', 'pages': [
            {'title': 'South Is Warm',
             'text': 'In TFC the temperature follows latitude: the further $(thing)south$() (towards +Z) you go, the '
                     'warmer it gets. In this pack, sea-level yearly averages run from about -18 °C at Z -10,000, '
                     'through +5 °C at Z 0 and +12 °C at Z 3,000, to +30 °C at Z 10,000. Rainfall changes from east '
                     'to west.'},
            {'title': 'The Default Spawn',
             'text': 'Without Terra Natalis, TFC spawns you within 1,000 blocks of $(item)Z 5,000$(): about 15 to '
                     '19 °C, a forgiving start. Seasons still turn, so plan for $(l:tfc:core_mechanics/climate)winter$() '
                     'early: a cellar, preserved food and warm clothes.'},
        ]},
        {'key': 'warmth', 'name': 'Staying Warm (and Cool)', 'icon': 'minecraft:campfire', 'pages': [
            {'title': 'Body Temperature',
             'text': '$(thing)Cold Sweat$() gives you a body temperature. Too cold and you slow down and take '
                     'damage; too hot brings heatstroke. In this pack you are comfortable down to about $(item)5 °C$() '
                     '(41 °F), lower than Cold Sweat\'s usual 10 °C.$(br2)For your whole $(thing)first day$() you are '
                     'immune, so you can get a fire and shelter going.'},
            {'title': 'Reading the Gauge',
             'text': 'The arrow in the body gauge over your hotbar ($(thing)Temperature Trend$()) shows whether you '
                     'are warming (up) or cooling (down); a double arrow means fast, a flat bar steady. Hold '
                     '$(item)Shift$() to see your body temperature and where it is heading, such as "38.3 -> 40.0°C": '
                     '37.0 °C (98.6 °F) is normal, and damage starts at 40.0 °C (104 °F) hot or 35.0 °C (95 °F) '
                     'cold. The number under the gauge, with a thermometer, is still Cold Sweat\'s own score.'},
            {'title': 'The "Inhospitable" Scare',
             'text': 'A few seconds after joining a world you may get the $(thing)Inhospitable$() advancement. It is a '
                     'false alarm from Cold Sweat and fires even on a warm day; it does $(thing)not$() mean your spawn '
                     'is too cold or hot. To see the real temperature, use $(item)/temp get @s world$().'},
            {'title': 'Dressing for the Weather',
             'text': 'Clothes and leather insulate: wool for the north, linen or burlap for the south (TFC Textile). '
                     'Scarves and gloves have their own slots. A fire, a torch or something hot in your hand warms '
                     'you; later, a $(l:province/caupona)hypocaust bath$() or a hot drink does too.'},
        ]},
        {'key': 'water', 'name': 'Moving Water', 'icon': 'tfc:wooden_bucket', 'pages': [
            {'title': 'Sources Are Precious',
             'text': 'A $(item)wooden bucket$() picks up a water source but can only pour flowing water. In this pack '
                     'a $(item)red or blue steel bucket$() can place real sources.$(br2)Create\'s open pipe ends and '
                     'hose pulleys $(thing)never$() place sources, not even late in the game; the hose pulley can '
                     'still drain a lake into tanks.'},
            {'title': 'Water Before Steel',
             'text': 'Before blue steel, water reaches new places through $(l:aquaeductus/aqueducts)aqueducts$(): a '
                     'lifter raises river water into a TFC stone aqueduct, and while it runs the line stays full and '
                     'its far end spills water into a pond, a ditch or a barrel. Water beside the line keeps farmland '
                     'moist.'},
        ]},
        {'key': 'travel', 'name': 'Getting Around', 'icon': 'reliable_gliders:glider', 'pages': [
            {'title': 'Water, Saddle, Wheel',
             'text': 'A $(item)boat$() is the fastest way along rivers and coasts. Wild horses, donkeys and mules '
                     'take a saddle knapped from leather; $(item)Z$() and $(item)X$() change their gait. A '
                     '$(item)hand cart$() moves a load by hand, an $(item)animal cart$() carries passengers.$(br2)A '
                     '$(item)sleeping bag$() lets you rest far from home without moving your spawn.'},
            {'spotlight': 'firmacivport:canoe_paddle', 'title': 'Shipwrights',
             'text': 'Firma: Civilization adds boats you build: a $(item)dugout canoe$() burned out of logs in the '
                     'Copper Age, a hide $(item)kayak$(), the Iron Age $(item)rowboat$() and the steel '
                     '$(item)sloop$(), which sails on the wind and carries cannons. Brass instruments read your '
                     'latitude, longitude and altitude.$(br2)The TFC field guide has a full chapter on them.'},
            {'spotlight': 'reliable_gliders:glider', 'title': 'The Glider',
             'text': 'Three wool cloth over a lumber frame, with yarn and sticks. Jump while falling to glide. It '
                     'wears down in flight and is mended with wool cloth; fire and lava below lift you.'},
        ]},
        {'key': 'anvil', 'name': 'The Anvil Helper', 'icon': 'tfc:metal/anvil/copper', 'pages': [
            {'title': 'Numbers on the Anvil',
             'text': 'The pack turns on the $(thing)Perfected Anvil Helper$() resource pack. On the TFC anvil screen, '
                     'each technique button shows how far it moves the work (for example -3, -6, +7, +13), a ruler '
                     'from 0 to 140 sits over the work bar, and a chart lists hit combinations.$(br2)It makes '
                     '$(l:tfc:metalworking/anvils#working)working$() metal far less guesswork.'},
            {'title': 'Credit',
             'text': 'Perfected Anvil Helper is by Vizzy, based on Simon\'s TFC Anvil GUI (CC BY 4.0), the same pack '
                     'TerraFirmaGreg uses. It can be turned off under Options, Resource Packs.'},
        ]},
    ],
}
