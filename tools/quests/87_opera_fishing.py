# TerraFormaRoma, by Travelboy22. Chapter: Fishing (group "opera"): Hands-On TFC Fishing, Firma Nets,
# TFC: Creepy-crawlies (port), Firma Fins and Firma Salting. From bait and a twig pole to nets, flippers and salt fish.
# Replaces aes side quests side_set_net, side_bait, side_salting_tub, side_salt_barrel, iter.flippers and
# lapidea side_fishing.
FG = 'tfc:field_guide tfc:'

CHAPTER = {
    'key': 'fishing', 'order': 87, 'group': 'opera', 'icon': 'handson_tfc_fishing:rod',
    'title': 'Piscatus', 'subtitle': 'Pole, net and salt: the catch, from the river to the larder.',
    'quests': [
        # --- The pole (main line) -----------------------------------------------------------------
        {'key': 'pole', 'x': 0, 'y': 0, 'deps': ['lapidea.workbench'], 'shape': 'octagon',
         'title': 'A Roman Fishing Pole', 'subtitle': 'No reel, the line tied to the tip.',
         'desc': ['Hands-On TFC Fishing, Travelboy22\'s fork of Hands-On Fishing, fishes the way Roman anglers did: '
                  'a long pole with the line tied to its tip, a cork float and a hook. The fish that bite are TFC\'s '
                  'own, by TFC\'s water, climate and season rules.',
                  'Three sticks on a diagonal at a workbench make a Fishing Pole. A plain pole lasts 64 casts and '
                  'holds small and middling fish.'],
         'guide_page': FG + 'food/fishing',
         'tasks': [{'item': 'handson_tfc_fishing:rod'}]},
        {'key': 'tackle', 'x': 2, 'y': 0, 'deps': ['pole'],
         'title': 'Float and Hook',
         'desc': ['A log and a string make four cork floats; a bone and a flint make two bone hooks. Flint turns up '
                  'now and then when you dig gravel. Any string or yarn is the line: TFC wool yarn spun on a '
                  'spindle, or plain string.'],
         'tasks': [{'item': 'handson_tfc_fishing:cork_float'}, {'item': 'handson_tfc_fishing:bone_hook'}]},
        {'key': 'first_catch', 'x': 4, 'y': 0, 'deps': ['tackle'],
         'title': 'Gone Fishing', 'subtitle': 'Strike when the float goes under.',
         'desc': ['Hold the pole and press sneak + right click: it comes out in front of you. Drag a line, a float, '
                  'a hook and bait onto it. Seeds, shellfish and worms are small bait; without bait fish bite three '
                  'times slower.',
                  'Right click to swing the float onto open water. When it goes under, right click to strike, then '
                  'hold right click to lift. When the line goes red, let go, then lift again. Every 5 pounds of fish '
                  'gives one raw fish, up to 8.'],
         'tasks': [{'item': '#c:foods/raw_fish'}]},
        {'key': 'bound', 'x': 6, 'y': 0, 'deps': ['first_catch'],
         'title': 'A Bound Pole',
         'desc': ['One jute fibre binds the pole: craft the two together, or put the fibre on the pole while you rig '
                  'it. A bound pole lasts 160 casts, holds bigger fish and feels every touch. Tick this when '
                  'your pole is bound.'],
         'tasks': [{'type': 'checkmark', 'icon': 'tfc:jute_fiber'}]},
        {'key': 'seasoned', 'x': 8, 'y': 0, 'deps': ['bound'],
         'title': 'A Seasoned Pole', 'subtitle': 'For the big ones.',
         'desc': ['One ash, hickory, willow or chestnut lumber makes a seasoned pole of it, the same way. It lasts '
                  '400 casts, casts further, and is the only pole that holds the longest giants. Tick this when your '
                  'pole is seasoned.'],
         'tasks': [{'type': 'checkmark', 'icon': 'tfc:wood/lumber/ash'}]},
        {'key': 'large_bait', 'x': 10, 'y': 0, 'deps': ['seasoned', 'ferrum.wrought_iron'], 'optional': True,
         'shape': 'heart', 'title': 'Big Bait, Big Fish',
         'desc': ['Raw fish is large bait. It needs a wrought iron hook or better, as in TFC; on a weaker hook it '
                  'counts as small bait. Large bait brings the predators, such as pike, trout, bass and salmon, four times as often '
                  'and other fish half as often.'],
         'tasks': [{'item': 'tfc:metal/fish_hook/wrought_iron'}]},
        # --- Bait and extras (above the line) -----------------------------------------------------
        {'key': 'journal', 'x': 0, 'y': -2, 'deps': ['pole'], 'optional': True, 'shape': 'heart',
         'title': 'The Angler\'s Journal',
         'desc': ['A book and a string. It lists every TFC fish: where and when it lives, your best weight and '
                  'stars, and what your next angler level asks for. Some fish only bite from a higher level.'],
         'tasks': [{'item': 'handson_tfc_fishing:angler_journal'}]},
        {'key': 'bait', 'x': 2, 'y': -2, 'deps': ['pole'],
         'title': 'Worms', 'subtitle': 'Bait for the hook.',
         'desc': ['A knife and two sticks make a worm stick (TFC: Creepy-crawlies). Look at mud and hold right '
                  'click: each dig takes about 3.5 seconds and finds a worm one time in five, more often in the '
                  'rain. A worm stick has 8 uses.'],
         'tasks': [{'item': 'creepycrawliesport:wormstick'}, {'item': 'creepycrawliesport:worm', 'count': 4}]},
        {'key': 'hand_net', 'x': 4, 'y': -2, 'deps': ['bait', 'agricultura.wool'], 'optional': True,
         'shape': 'heart', 'title': 'The Hand Net',
         'desc': ['Three sticks and a wool or silk cloth make a hand net. Right click a bee to catch it as bait. It '
                  'also grabs a TFC fish, crab or squid that is out of the water, before it flops back in. 64 uses.'],
         'tasks': [{'item': 'creepycrawliesport:net'}]},
        {'key': 'metal_hook', 'x': 6, 'y': -2, 'deps': ['first_catch', 'lapidea.copper_anvil'], 'optional': True,
         'shape': 'heart', 'title': 'Forged Hooks',
         'desc': ['TFC\'s fish hooks, forged on an anvil, go on the pole as they are: the better the metal, the '
                  'longer you have to strike. TFC\'s own metal fishing rods (hook, sticks and string) still work '
                  'too.'],
         'tasks': [{'item': 'tfc:metal/fish_hook/copper|tfc:metal/fish_hook/bronze|tfc:metal/fish_hook/bismuth_bronze|'
                            'tfc:metal/fish_hook/black_bronze|tfc:metal/fish_hook/wrought_iron',
                    'title': 'Any metal fish hook'}]},
        {'key': 'basket', 'x': 2, 'y': 2, 'deps': ['tackle'], 'optional': True, 'shape': 'heart',
         'title': 'The Tackle Basket',
         'desc': ['Five straw in a U with two jute fibre up the middle. It holds nine stacks of hooks, bait, lines '
                  'and floats, and nothing else. Sneak and right click a block to set it down by the water; break it '
                  'to pick it up with everything inside.'],
         'tasks': [{'item': 'handson_tfc_fishing:tackle_basket'}]},
        # --- Nets and flippers --------------------------------------------------------------------
        {'key': 'set_net', 'x': 4, 'y': 2, 'deps': ['first_catch'],
         'title': 'Nets for Fish', 'subtitle': 'Let the river do the work.',
         'desc': ['Firma Nets, Travelboy22\'s mod. A row of lumber, a row of three jute nets (five jute fibre each) '
                  'and a row of loose rocks make a set net. Use it on one end in the water, then on the other, in a '
                  'straight line up to 16 blocks. Each block of net takes one set net; it hangs under the water, so '
                  'boats pass over it.',
                  'Each block catches about two fish a day in a lake or river and one in salt water, even while you '
                  'are away. Fish in the mesh stay fresh until you take them out.'],
         'guide_page': FG + 'firmanets/set_net',
         'tasks': [{'item': 'firmanets:set_net', 'count': 4}]},
        {'key': 'net_strung', 'x': 6, 'y': 2, 'deps': ['set_net'],
         'title': 'Across the Current',
         'desc': ['In a river, string the net across the current or at a slant: a net lying along the flow catches a '
                  'quarter as much. Pick the far end up a bank and the net reaches up to three blocks high; pieces '
                  'that touch join into one net. Use any part to open the catch, sneak-use to haul it all in. '
                  'Mend a torn net with jute fibre. Tick this when your net is strung.'],
         'tasks': [{'type': 'checkmark', 'icon': 'firmanets:set_net'}]},
        {'key': 'cast_net', 'x': 8, 'y': 2, 'deps': ['set_net'],
         'title': 'The Cast Net',
         'desc': ['Two jute nets, three jute fibre and four loose rocks. Hold use to wind up and let go to throw it '
                  '4 to 12 blocks; the arc shows where it lands. It sinks and closes on up to four fish. Use it again '
                  'to reel it in. Mend it with jute fibre in a crafting grid.'],
         'guide_page': FG + 'firmanets/cast_net',
         'tasks': [{'item': 'firmanets:cast_net'}]},
        {'key': 'flippers', 'x': 10, 'y': 2, 'deps': ['cast_net', 'agricultura.leather', 'aes.barrel'],
         'title': 'Wooden Flippers', 'subtitle': 'For wading out to the nets.',
         'desc': ['Firma Fins, Travelboy22\'s mod. Four lumber of one wood, two leather and a glue, with a knife, '
                  'make a pair of flippers. Wear them in the boots slot or the Curios feet slot.',
                  'Sprint-swimming is 75% faster and walking under water 20% faster, but you walk 15% slower on '
                  'land. River currents do not push you. They wear only while you swim; lumber in a crafting grid '
                  'repairs them.'],
         'guide_page': FG + 'crafting/flippers',
         'tasks': [{'item': '#firmafins:flippers', 'title': 'Any wooden flippers'}]},
        # --- Salting the catch --------------------------------------------------------------------
        {'key': 'salting_tub', 'x': 6, 'y': 4, 'deps': ['set_net', 'aes.salt'],
         'title': 'Salt-Cured', 'subtitle': 'Salt fish, as the Romans did.',
         'desc': ['Firma Salting, Travelboy22\'s mod. Five lumber of one wood make a salting tub. Fill it with raw '
                  'fish or meat and one salt for every two pieces, then press Seal (or sneak-use it with an empty '
                  'hand).'],
         'guide_page': FG + 'firmasalting/salting_tub',
         'tasks': [{'item': '#firmasalting:salting_tubs', 'title': 'Any salting tub'}]},
        {'key': 'salt_cured', 'x': 8, 'y': 4, 'deps': ['salting_tub'],
         'title': 'Two Days in Salt',
         'desc': ['After two days on TFC\'s calendar the food is Salt-Cured and spoils at a quarter of the usual '
                  'rate. Opening the tub early cancels the cure and gives your salt back. Tick this when your first '
                  'catch is cured.'],
         'guide_page': FG + 'firmasalting/salt_cured',
         'tasks': [{'type': 'checkmark', 'icon': 'tfc:food/cod'}]},
        {'key': 'salt_barrel', 'x': 10, 'y': 4, 'deps': ['salt_cured'],
         'title': 'Salt Barrel', 'subtitle': 'Pack it down for the winter.',
         'desc': ['Seven lumber around one salt make a salt barrel. Fill it with sixteen salt, as you would a '
                  'composter (sneak to pour a whole stack). Once full, put in up to nine stacks of Salt-Cured food '
                  'and seal it: sealed, the food keeps one to two years. Opening the barrel unpacks it.'],
         'guide_page': FG + 'firmasalting/salt_barrel',
         'tasks': [{'item': '#firmasalting:salt_barrels', 'title': 'Any salt barrel'}]},
    ],
}
