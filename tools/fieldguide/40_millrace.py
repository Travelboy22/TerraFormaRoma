# TerraFormaRoma, by Travelboy22. Liber Coloni, category: Create: Millrace.
CATEGORY = {
    'key': 'millrace', 'name': 'Create: Millrace', 'icon': 'createmillrace:water_wheel_7x7',
    'description': 'Travelboy22\'s big water wheels (7x7, 9x9, 11x11) and the Water Wheel Bearing for wheels you build.',
    'entries': [
        {'key': 'big_wheels', 'name': 'Big Water Wheels', 'icon': 'createmillrace:water_wheel_7x7', 'pages': [
            {'title': 'Big Water Wheels',
             'text': '$(thing)Create: Millrace$() adds water wheels far bigger than Create\'s. Like Create, the size '
                     'counts the ring of water around the wheel: Create\'s small wheel is "3x3" and its large one '
                     '"5x5".$(br2)$(li)$(thing)7x7$(): 2.67 RPM, 1,152 stress units$(li)$(thing)9x9$(): 2 RPM, 2,048'
                     '$(li)$(thing)11x11$(): 1.6 RPM, 3,200'},
            {'spotlight': 'createmillrace:water_wheel_7x7', 'title': 'Recipes',
             'text': '7x7: planks, 4 large water wheels, andesite casing. The 9x9 wraps a 7x7 in large wheels and '
                     '$(item)wrought iron sheets$(); the 11x11 wraps a 9x9 in large wheels and $(item)steel '
                     'sheets$() (pack changes).'},
            {'title': 'The Water Rule',
             'text': '$(thing)A river$(): if at least half of the bottom edge of the ring dips into $(thing)moving$() '
                     'water, such as a TFC river, the wheel turns at full speed, in the direction the water runs '
                     '(a pack setting).$(br2)$(thing)Or a waterfall$(): water under the wheel and moving water down '
                     'one side; that side sets the direction, both sides cancel out.'},
            {'text': 'Put the hub of a 7x7 three blocks above the river surface, a 9x9 four, an 11x11 five, with '
                     'the axle across the river. Fresh, salt and spring water all work.$(br2)'
                     '$(item)Engineer\'s Goggles$() show how many cells are wet and what is missing.'},
            {'title': 'Building One',
             'text': 'A big wheel only goes on a sideways axis, where its whole square is clear. Connect shafts to '
                     'either face of the centre.$(br2)Easiest: straddle a river. Without one, a channel of water '
                     'under the wheel and a waterfall down one side, fed by a source above that side\'s top corner.'},
            {'title': 'Mind the Transmission',
             'text': 'A loaded 11x11 gives 3,200 stress units, more than Create\'s own shafts carry (2,048). Use '
                     '$(l:gradus/tiers)bronze parts$() or better from the wheel.'},
        ]},
        {'key': 'bearing', 'name': 'The Water Wheel Bearing', 'icon': 'createmillrace:water_wheel_bearing', 'pages': [
            {'spotlight': 'createmillrace:water_wheel_bearing', 'title': 'A Wheel of Your Own',
             'text': 'A Create water wheel on a windmill bearing. It turns a wheel you build yourself, of almost any '
                     'blocks.'},
            {'title': 'Building',
             'text': 'Place the bearing facing where the wheel will be, and build the wheel in front of it. In the '
                     'front layer, touching blocks join by themselves; thicker wheels need Super Glue or chassis.'
                     '$(br2)Right-click the bearing with an $(thing)empty hand$() to assemble; again to take it apart.'},
            {'title': 'Water and Speed',
             'text': 'If the wheel reaches N blocks from the axle, it needs water in the ring N+1 blocks out, by the '
                     '$(l:millrace/big_wheels)big-wheel rule$(). It turns at 8/(N+1) RPM and gives three quarters of '
                     'a big wheel of the same size, plus half again per extra layer of depth, up to 3 layers. The '
                     'most reach is 15 blocks.'},
            {'title': 'Build It Round',
             'text': 'Sizes are measured as circles, so square corners fail. A wheel must fill $(item)70%$() of its '
                     'outer edge, and its rim must be held on $(item)3 spokes$(), plus one per 4 blocks of reach. '
                     'Spokes run from near the hub out to the rim. Wheels reaching under 2 blocks are exempt.'},
            {'text': 'A wheel that breaks a rule assembles but stands still, and the goggles say why ("too sparse", '
                     '"too few spokes"). Thick wheels need water across every layer: feed the waterfall from a '
                     'trough along the top of the side.$(br2)A good first build: a round wheel of planks five blocks '
                     'across, with the water ring one block outside it.'},
        ]},
        {'key': 'materials', 'name': 'Wheel Materials', 'icon': 'create:brass_sheet', 'pages': [
            {'title': 'Upgrading',
             'text': 'Right-click a wheel or bearing with a material to change it. Big wheels take 2, 3 or 4 times '
                     'the amount (7x7, 9x9, 11x11).$(li)$(thing)Wood$(): any planks, looks only$(li)$(thing)Andesite'
                     '$(): 4 andesite alloy, x1.5 stress$(li)$(thing)Copper$(): 4 copper sheets, x2'
                     '$(li)$(thing)Brass$(): 4 brass sheets, x3'},
            {'text': '$(li)$(thing)Industrial iron$(): a block of industrial iron, x4.$(br2)The '
                     '$(thing)Millwright\'s Handbook$() (a book and any Millrace wheel or the bearing) has the details '
                     'and small tasks with rewards.'},
        ]},
    ],
}
