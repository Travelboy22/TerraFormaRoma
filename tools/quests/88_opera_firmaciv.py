# TerraFormaRoma, by Travelboy22. Chapter: Firma: Civilization (group "opera"): the shipwright's line, from the
# dugout canoe to the sloop, plus cannons, navigation instruments and roofing. Mod: Firma: Civilization
# (Unofficial Port), mod id firmacivport, with aleki's Nifty Ships (alekiships) inside it. Boats are built in the
# world, not crafted, so their quests ask for the parts and end in a checkmark. Replaces the boat quests that were
# in Iter (47_iter.py).
FG = 'tfc:field_guide tfc:firmacivport/'

CHAPTER = {
    'key': 'firmaciv', 'order': 88, 'group': 'opera', 'icon': 'firmacivport:canoe_with_paddle_icon_only',
    'title': 'Firma: Civilization', 'subtitle': 'Mare nostrum: from the dugout to the sloop.',
    'quests': [
        {'key': 'start', 'x': 0, 'y': 0, 'deps': ['iter.start'], 'shape': 'octagon',
         'title': 'The Shipwright', 'subtitle': 'Rivers are roads.',
         'desc': ['Firma: Civilization adds the boats of a TerraFirmaCraft world: a dugout canoe burnt out of logs, '
                  'a hide kayak, the rowboat and the sailing sloop, all built where they will float. Travelboy22 '
                  'ported it to this version.',
                  'The TFC field guide has a full Firma: Civilization category. Start with a paddle: lumber on a '
                  'stick.'],
         'guide_page': 'patchouli:liber_coloni patchouli:beginning/travel',
         'tasks': [{'item': 'firmacivport:canoe_paddle'}]},
        # --- Canoe and kayak -------------------------------------------------------------------------------
        {'key': 'canoe', 'x': 2, 'y': 0, 'deps': ['start', 'lapidea.saw'],
         'title': 'The Dugout Canoe', 'guide_page': FG + 'canoe',
         'desc': ['Lay three stripped logs of a soft wood (Douglas fir, pine, palm, spruce, sequoia, kapok, mangrove, '
                  'white cedar or willow) end to end. Saw each one until it is roughed out, carve the inside with an '
                  'axe, then light it with a firestarter. It smoulders as long as a pit kiln, then it is a canoe.',
                  'A canoe seats two and is steered from the back; a paddle in hand gives full speed, two paddlers go '
                  'faster. Mend it with lumber. Tick this when yours floats.'],
         'tasks': [{'type': 'checkmark', 'icon': 'firmacivport:canoe_with_paddle_icon_only'}]},
        {'key': 'waterproof_hide', 'x': 2, 'y': 2, 'deps': ['canoe'], 'optional': True,
         'title': 'Waterproof Hide', 'guide_page': FG + 'kayak',
         'desc': ['Seal a large prepared hide in a barrel with 100 mB of tallow or olive oil, or work eight beeswax '
                  'into it at the workbench. Either way it sheds water.'],
         'tasks': [{'item': 'firmacivport:large_waterproof_hide', 'count': 2}]},
        {'key': 'kayak', 'x': 4, 'y': 2, 'deps': ['waterproof_hide'], 'shape': 'heart', 'optional': True,
         'title': 'A Boat You Can Carry', 'guide_page': FG + 'kayak',
         'desc': ['Two waterproof hides, three lumber and four string make a kayak; lumber on both ends of a stick '
                  'makes its double paddle. It is the fastest boat for one, and the only one that turns back into '
                  'an item when you break it, so it comes with you over land.'],
         'tasks': [{'item': 'firmacivport:kayak'}, {'item': 'firmacivport:kayak_paddle'}]},
        # --- Rowboat (Iron Age) ----------------------------------------------------------------------------
        {'key': 'scaffolding', 'x': 4, 'y': 0, 'deps': ['canoe'],
         'title': 'Shipwright\'s Scaffolding', 'guide_page': FG + 'rowboat',
         'desc': ['Bigger boats are built on scaffolding that holds the timbers in place: seven lumber make one '
                  'sloped shipwright\'s scaffold. A rowboat needs six, laid in a 2 by 3 ring by the water, all '
                  'sloping inward.'],
         'tasks': [{'item': 'firmacivport:watercraft_frame_angled', 'count': 6}]},
        {'key': 'copper_bolts', 'x': 6, 'y': 0, 'deps': ['scaffolding', 'aes.bronze_anvil'],
         'title': 'Copper Bolts', 'guide_page': FG + 'rowboat',
         'desc': ['A copper ingot on a bronze anvil or better gives four copper bolts. Each scaffold takes four '
                  'planks of a hardwood (acacia, ash, aspen, birch, blackwood, chestnut, hickory, maple, oak, '
                  'rosewood or sycamore), then four bolts, driven in with a hammer in your off hand. A rowboat takes '
                  '24 bolts.'],
         'tasks': [{'item': 'firmacivport:copper_bolt', 'count': 24}]},
        {'key': 'oarlocks', 'x': 8, 'y': 0, 'deps': ['copper_bolts', 'ferrum.wrought_iron'],
         'title': 'Oars and Oarlocks', 'guide_page': FG + 'rowboat',
         'desc': ['Two oarlocks, smithed from wrought iron double ingots, go in the middle of the finished frames. '
                  'Two sticks over a wooden slab make an oar; use one on each oarlock of the built boat.'],
         'tasks': [{'item': 'alekiships:oarlock', 'count': 2}, {'item': 'alekiships:oar', 'count': 2}]},
        {'key': 'rowboat', 'x': 10, 'y': 0, 'deps': ['oarlocks'], 'shape': 'octagon',
         'title': 'The Rowboat', 'guide_page': FG + 'rowboat',
         'desc': ['With planks, bolts and oarlocks in place the frames become a hull. The rowboat seats three, or two '
                  'animals (horses included), with room for two more containers at the stern. You row facing '
                  'backwards; third-person view helps. Tick this when it floats.'],
         'tasks': [{'type': 'checkmark', 'icon': 'alekiships:rowboat_icon_only'}]},
        {'key': 'cargo', 'x': 10, 'y': 2, 'deps': ['rowboat'], 'shape': 'heart', 'optional': True,
         'title': 'Cargo and Moorings', 'guide_page': FG + 'watercraft',
         'desc': ['Any seat but the pilot\'s can hold a chest, a barrel, a large vessel, a workbench or an anvil: use '
                  'it on the seat, and use it again to open it. Break it to take it back. Animals grow restless after '
                  'two days aboard and leave after three.',
                  'Tie a lead to a boat\'s cleat to tow it, pull it ashore or moor it to a fence; two leads to two '
                  'fences hold a big ship at a dock. A damaged boat is mended with planks of its wood. Tick this '
                  'when a boat is moored.'],
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:lead'}]},
        # --- Sloop (Steel Age) -----------------------------------------------------------------------------
        {'key': 'hull', 'x': 12, 'y': 0, 'deps': ['rowboat', 'ingenium.steel'],
         'title': 'A Ship\'s Hull', 'guide_page': FG + 'sloop',
         'desc': ['The sloop is four blocks wide and over eight long. Its hull is 18 sloped and 6 flat scaffolds '
                  '(two sloped make two flat), each finished with four hardwood planks and four copper bolts: 96 '
                  'bolts in all. Four steel cleats, smithed from steel double ingots, complete it.'],
         'tasks': [{'item': 'firmacivport:watercraft_frame_flat', 'count': 6},
                   {'item': 'alekiships:cleat', 'count': 4}]},
        {'key': 'rigging', 'x': 14, 'y': -1, 'deps': ['hull'],
         'title': 'Sails and Rigging', 'guide_page': FG + 'sloop',
         'desc': ['Six wool cloth and three string make a small sail, the jib. Three small sails and three string '
                  'make a medium one, the mainsail. Nine jute fibre twist into a coil of rope; the rigging takes '
                  'eight.'],
         'tasks': [{'item': 'firmacivport:small_triangular_sail'}, {'item': 'firmacivport:medium_triangular_sail'},
                   {'item': 'firmacivport:rope_coil', 'count': 8}]},
        {'key': 'anchor', 'x': 14, 'y': 1, 'deps': ['hull'],
         'title': 'The Anchor', 'guide_page': FG + 'sloop',
         'desc': ['A steel double sheet on a steel anvil becomes an anchor. Lowered from the windlass at the bow it '
                  'holds the ship still, as long as it reaches the sea floor and the sails are furled.'],
         'tasks': [{'item': 'alekiships:anchor'}]},
        {'key': 'sloop', 'x': 16, 'y': 0, 'deps': ['rigging', 'anchor'], 'shape': 'octagon', 'size': 1.5,
         'title': 'The Sloop', 'subtitle': 'Mare nostrum.', 'guide_page': FG + 'sloop',
         'desc': ['Once the hull is done, look for the blue hammer icon and add what it shows, stage by stage, all '
                  'of one wood: stripped logs for the keel (8), mast (12), boom (8) and bowsprit (6), 20 planks of '
                  'deck, 8 lumber each for the bow and stern railings, the two sails, the anchor and the rope.',
                  'It carries seven people, thirteen containers and up to six cannons. Tick this when it is built.'],
         'tasks': [{'type': 'checkmark', 'icon': 'alekiships:sloop_icon_only'}]},
        {'key': 'sailing', 'x': 18, 'y': 1, 'deps': ['sloop'], 'shape': 'heart', 'optional': True,
         'title': 'Under Sail', 'guide_page': FG + 'watercraft',
         'desc': ['Walk to the mast and use the sail icons to raise the sails, then take the helm at the stern. Forward '
                  'and back let the main sheet out and haul it in; left and right turn the rudder.',
                  'The wind is TerraFirmaCraft\'s and changes with place and weather; a gauge on screen shows it and '
                  'your speed. Tick this when you have sailed.'],
         'tasks': [{'type': 'checkmark', 'icon': 'firmacivport:medium_triangular_sail'}]},
        {'key': 'cannon', 'x': 18, 'y': -1, 'deps': ['sloop'], 'shape': 'heart', 'optional': True,
         'title': 'Broadside', 'guide_page': FG + 'cannon',
         'desc': ['Three cannon barrels (wrought iron double sheets), two lumber and two wrought iron rods make a '
                  'cannon. Set it on one of the sloop\'s cannon ports, or on the ground. Load gunpowder, unrefined '
                  'paper and a cannonball (a wrought iron double ingot), then fire it with flint and steel.'],
         'tasks': [{'item': 'firmacivport:cannon'}, {'item': 'alekiships:cannonball'}]},
        # --- Navigation ------------------------------------------------------------------------------------
        {'key': 'compass', 'x': 2, 'y': -2, 'deps': ['canoe'], 'shape': 'heart', 'optional': True,
         'title': 'True North', 'guide_page': FG + 'navigation',
         'desc': ['A lens over a magnetic rock over a bowl makes a compass. This one always points north.'],
         'tasks': [{'item': 'firmacivport:firmaciv_compass'}]},
        {'key': 'sextant', 'x': 4, 'y': -2, 'deps': ['compass', 'ingenium.brass'], 'optional': True,
         'title': 'The Sextant', 'guide_page': FG + 'navigation',
         'desc': ['Smith an unfinished sextant from a brass double ingot and finish it with a lens and brass '
                  'mechanisms. Use it to read your latitude: 0 degrees at the equator, 90 at the poles. Readings '
                  'appear in chat with a small error; click one to copy it.'],
         'tasks': [{'item': 'firmacivport:sextant'}]},
        {'key': 'nav_clock', 'x': 6, 'y': -3, 'deps': ['sextant'], 'optional': True,
         'title': 'The Navigator\'s Timepiece', 'guide_page': FG + 'navigation',
         'desc': ['An unfinished timepiece from a brass double sheet, with two lenses and three brass mechanisms. It '
                  'keeps the time at the prime meridian, and so gives your longitude. A degree is about 222 blocks.'],
         'tasks': [{'item': 'firmacivport:nav_clock'}]},
        {'key': 'barometer', 'x': 6, 'y': -1, 'deps': ['sextant'], 'optional': True,
         'title': 'The Barometer', 'guide_page': FG + 'navigation',
         'desc': ['An unfinished barometer from a brass sheet, with brass mechanisms and a glass bottle of water. It '
                  'reads the air pressure, and so your height above or below the sea.'],
         'tasks': [{'item': 'firmacivport:barometer'}]},
        # --- Roofing ---------------------------------------------------------------------------------------
        {'key': 'thatch_roofing', 'x': 0, 'y': 2, 'deps': ['start'], 'shape': 'heart', 'optional': True,
         'title': 'A Pitched Roof',
         'desc': ['Two thatch stacked in the grid make four angled thatch; two side by side make four thatch slabs. '
                  'Three planks in a column make six wooden roofing of that wood. Crafting the thatch back gives '
                  'straw.'],
         'tasks': [{'item': 'firmacivport:thatch_roofing|firmacivport:thatch_roofing_slab|'
                            'firmacivport:wood/acacia_roofing|firmacivport:wood/ash_roofing|'
                            'firmacivport:wood/aspen_roofing|firmacivport:wood/birch_roofing|'
                            'firmacivport:wood/blackwood_roofing|firmacivport:wood/chestnut_roofing|'
                            'firmacivport:wood/douglas_fir_roofing|firmacivport:wood/hickory_roofing|'
                            'firmacivport:wood/kapok_roofing|firmacivport:wood/mangrove_roofing|'
                            'firmacivport:wood/maple_roofing|firmacivport:wood/oak_roofing|'
                            'firmacivport:wood/palm_roofing|firmacivport:wood/pine_roofing|'
                            'firmacivport:wood/rosewood_roofing|firmacivport:wood/sequoia_roofing|'
                            'firmacivport:wood/spruce_roofing|firmacivport:wood/sycamore_roofing|'
                            'firmacivport:wood/white_cedar_roofing|firmacivport:wood/willow_roofing',
                    'count': 4, 'title': 'Any thatch or wooden roofing'}]},
    ],
}
