# TerraFormaRoma, by Travelboy22. Chapter: Hands-On TerraFirmaCraft (group "opera"): TFC's blocks worked by hand.
# The mod adds no items, so this is a short tour: one quest per station, each unlocked by the age quest where that
# TFC block arrives. Item tasks prove the block; a checkmark stands for working it by hand.
LARGE_VESSELS = '|'.join(['tfc:ceramic/large_vessel'] + [f'tfc:ceramic/large_vessel/{c}' for c in (
    'white', 'orange', 'magenta', 'light_blue', 'yellow', 'lime', 'pink', 'gray', 'light_gray', 'cyan', 'purple',
    'blue', 'brown', 'green', 'red', 'black')])
METAL_ANVILS = '|'.join(f'tfc:metal/anvil/{m}' for m in (
    'copper', 'bronze', 'bismuth_bronze', 'black_bronze', 'wrought_iron', 'steel', 'black_steel', 'red_steel',
    'blue_steel'))
SALADS = '|'.join(f'tfc:food/{n}_salad' for n in ('fruit', 'grain', 'vegetables', 'protein', 'dairy'))

CHAPTER = {
    'key': 'handson', 'order': 86, 'group': 'opera', 'icon': 'tfc:quern',
    'title': 'Hands-On TerraFirmaCraft', 'subtitle': 'Work the quern, the anvil and the fire with your own hands.',
    'quests': [
        # --- Stone Age ---------------------------------------------------------------------------
        {'key': 'start', 'x': 0, 'y': 0, 'deps': ['lapidea.rock'], 'shape': 'octagon',
         'title': 'Manibus Tuis', 'subtitle': 'With your own hands.',
         'desc': ['Hands-On TerraFirmaCraft by Travelboy22 turns TFC\'s workstations into places you work in the '
                  'world. Use a TFC block (right-click, not sneaking) and the camera comes to it: you turn the quern '
                  'by its handle, strike the anvil, knap the stone in front of you. TFC still makes every result, '
                  'with its own recipes, heat and timers.',
                  'In a station, items move as in any inventory: click, shift-click, drag and the wheel. A sheet of '
                  'paper beside the block opens TFC\'s usual screen. Escape or E leaves, or just walk away. With '
                  'stations side by side, move the cursor to the screen\'s edge to fly over to the next one.',
                  'Sneak and use keeps TFC\'s own sneak action; with an empty hand it picks the block up with Carry '
                  'On. A bucket, jug or mold in hand gets TFC\'s own use of the block.'],
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:paper'}]},
        {'key': 'knapping', 'x': 2, 'y': 0, 'deps': ['start'],
         'title': 'Knapping in Your Hands',
         'desc': ['Right-click with two loose rocks (or clay, fire clay, leather or a goat horn). The piece floats in '
                  'front of you as TFC\'s 5 by 5 grid. Click squares to knock them off, or hold the button and drag '
                  'across several.',
                  'The finished piece lies beside the slab: click it to take it, and a fresh slab comes up while you '
                  'have enough left. Tick this when you have knapped a head this way.'],
         'tasks': [{'item': '#tfc:rock_knapping', 'count': 2, 'title': 'Any loose rock'},
                   {'type': 'checkmark', 'icon': 'tfc:stone/knife_head/igneous_extrusive'}]},
        {'key': 'firepit', 'x': 4, 'y': 0, 'deps': ['knapping', 'lapidea.firepit'],
         'title': 'Tending the Fire',
         'desc': ['Use a firepit with an empty hand, food or a log. Lay logs on the pile leaning beside it (a grey log '
                  'shows where) or drop them into the fire: only the burning log lies in the fire, the rest wait on '
                  'the pile. Put food on it to cook and take what is done from the stones of the ring.',
                  'To light it, hold Shift and use the fire starter, as in TFC. Tick this when you have cooked '
                  'something this way.'],
         'tasks': [{'type': 'observation', 'observe': 'tfc:firepit', 'icon': 'tfc:firepit'},
                   {'type': 'checkmark', 'icon': 'tfc:firestarter'}]},
        {'key': 'salad', 'x': 4, 'y': -2, 'deps': ['firepit'], 'optional': True, 'shape': 'heart',
         'title': 'A Bowl of Greens',
         'desc': ['Right-click with a bowl in hand. Drop up to five foods into it and take the salad; the bowls come '
                  'from your hand. Rotten food spoils it, as in TFC.'],
         'tasks': [{'item': SALADS, 'title': 'Any salad'}]},
        {'key': 'pot', 'x': 6, 'y': 0, 'deps': ['firepit', 'lapidea.pit_kiln'],
         'title': 'Pot and Grill',
         'desc': ['A fired pot set on a firepit is a station too: logs go under it, up to five ingredients in. Water '
                  'and soup stay TFC\'s own bucket and bowl uses. A wrought iron grill works the same way, with up to '
                  'five things on the grate.',
                  'Tick this when a pot has cooked by hand.'],
         'tasks': [{'item': 'tfc:pot'}, {'type': 'checkmark', 'icon': 'tfc:pot'}]},
        {'key': 'vessel', 'x': 8, 'y': 0, 'deps': ['pot', 'lapidea.fired'],
         'title': 'Lids On, Lids Off',
         'desc': ['A placed large vessel opens with its lid lying beside it. Lay things in, then click the lid to put '
                  'it on and seal the vessel; click the vessel to open it again. The powderkeg works the same way.',
                  'Tick this when you have sealed one.'],
         'tasks': [{'item': LARGE_VESSELS, 'title': 'Any large vessel'},
                   {'type': 'checkmark', 'icon': 'tfc:ceramic/large_vessel'}]},
        {'key': 'pan', 'x': 8, 'y': -2, 'deps': ['pot', 'lapidea.ore'],
         'title': 'Swirling the Pan',
         'desc': ['Stand in water and right-click with a filled gold pan, then hold the button and swirl the mouse in '
                  'circles. Four full swirls wash the pan, and TFC gives what was in it.',
                  'A sluice is worked by hand too: shovel soil onto its head, a handful per click, and TFC washes it '
                  'while water runs through. Tick this when you have washed a pan.'],
         'icon': 'minecraft:gravel',
         'tasks': [{'item': 'tfc:pan/empty'}, {'type': 'checkmark', 'icon': 'tfc:pan/filled'}]},
        # --- Forge and anvil ---------------------------------------------------------------------
        {'key': 'forge', 'x': 4, 'y': 2, 'deps': ['firepit', 'lapidea.forge'],
         'title': 'Feeding the Forge',
         'desc': ['Use the charcoal forge with anything in hand. Charcoal goes into the bed, pieces into the coals; a '
                  'thermometer beside it reads the heat as TFC\'s screen does.',
                  'Later, with TFC bellows beside, behind or on top of the forge, pull the bellows handle down in the '
                  'station to pump them. Tick this when you have heated a piece.'],
         'tasks': [{'type': 'observation', 'observe': 'tfc:charcoal_forge', 'icon': 'minecraft:charcoal'},
                   {'type': 'checkmark', 'icon': 'tfc:bellows'}]},
        {'key': 'weld', 'x': 6, 'y': 2, 'deps': ['forge', 'lapidea.rock_anvil'],
         'title': 'The Weld',
         'desc': ['Use the anvil (anything in hand but a prospector\'s pick). You look down on it: each empty place '
                  'shows TFC\'s faint picture of what goes there (the piece, a second piece, flux, the hammer).',
                  'Lay two hot ingots, flux and your hammer in their places. TFC\'s weld button lights up when the '
                  'weld can be struck: click it. Tick this when your first double ingot is welded.'],
         'tasks': [{'type': 'observation', 'observe': '#tfc:anvils', 'icon': 'tfc:rock/anvil/granite'},
                   {'type': 'checkmark', 'icon': 'tfc:metal/double_ingot/copper'}]},
        {'key': 'forging', 'x': 8, 'y': 2, 'deps': ['weld', 'lapidea.copper_anvil'],
         'title': 'Strike by Strike',
         'desc': ['On a metal anvil, pick a plan in the book beside it. TFC\'s eight technique buttons lie in front, '
                  'two rows of four: click one to strike. Above them floats TFC\'s work bar: the green arrow is your '
                  'work, the red mark the target. The plan\'s three rules sit over it and turn green once met.',
                  'Tick this when you have forged something.'],
         'tasks': [{'item': METAL_ANVILS, 'title': 'Any metal anvil'},
                   {'type': 'checkmark', 'icon': 'tfc:metal/hammer/copper'}]},
        # --- Bronze Age and later ----------------------------------------------------------------
        {'key': 'quern', 'x': 10, 'y': 0, 'deps': ['forging', 'aes.quern'],
         'title': 'Turning the Quern', 'subtitle': 'Round and round.',
         'guide_page': 'patchouli:liber_coloni patchouli:changes/milling',
         'desc': ['Set the handstone on the quern and use it. Lay grain (or anything TFC grinds) on the stone, hold '
                  'the handle and turn it round with the mouse. Every full turn grinds once and wears the handstone, '
                  'as in TFC. A quern turned by an axle stays automatic.',
                  'Tick this when you have ground something by hand.'],
         'tasks': [{'item': 'tfc:quern'}, {'item': 'tfc:handstone'},
                   {'type': 'checkmark', 'icon': 'tfc:handstone'}]},
        {'key': 'barrel', 'x': 12, 'y': 0, 'deps': ['quern', 'aes.barrel'],
         'title': 'Sealing the Barrel',
         'desc': ['Use an upright barrel and drop the item into it. Set a bucket or jug on the spot beside it and TFC '
                  'fills or empties it; it comes back on the other side. TFC\'s lid rests tilted beside the top: '
                  'click it to seal the barrel, and again to lift it off.',
                  'Tick this when you have sealed a barrel this way.'],
         'tasks': [{'item': '#tfc:barrels|tfc:wood/barrel/oak', 'title': 'Any barrel'},
                   {'type': 'checkmark', 'icon': 'tfc:wood/barrel/oak'}]},
        {'key': 'nest_box', 'x': 12, 'y': -2, 'deps': ['quern', 'agricultura.eggs'], 'optional': True,
         'shape': 'heart', 'title': 'Eggs from the Straw',
         'desc': ['Use a nest box to lay eggs in or take them out of the straw by hand.'],
         'tasks': [{'item': 'tfc:nest_box'}]},
        {'key': 'furnace', 'x': 12, 'y': 2, 'deps': ['forging', 'ingenium.blast_furnace'],
         'title': 'Crucible and Blast Furnace',
         'desc': ['Use the crucible with anything in hand: drop what melts into its mouth and set a mold on the '
                  'pouring spot to fill it. Scroll TFC\'s list of what is inside with the wheel or by dragging its '
                  'handle. A fire clay mold table works the same way: set the mold on it, take what was cast.',
                  'At the blast furnace, set the tuyere in front, press the button on the bellows to pump it and read '
                  'the thermometer beside it. Tick this when you have run a melt.'],
         'tasks': [{'item': 'tfc:crucible'},
                   {'type': 'checkmark', 'icon': 'tfc:blast_furnace'}]},
    ],
}
