# TerraFormaRoma, by Travelboy22. Chapter: Create: Millrace (group "opera"): big water wheels and the bearing.
MILL_SPIN = ('In this pack a river is enough: set the wheel so its bottom edge dips into moving water (a TFC '
             'river) and it turns at full speed, in the direction the river runs. A waterfall down one side of '
             'still water works too. Engineer\'s Goggles show what it still needs.')
GUIDE = 'patchouli:liber_coloni patchouli:millrace/'

CHAPTER = {
    'key': 'millrace', 'order': 80, 'group': 'opera', 'icon': 'createmillrace:water_wheel_7x7',
    'title': 'Create: Millrace', 'subtitle': 'Great water wheels, from the mills of Barbegal to wheels of your own design.',
    'quests': [
        {'key': 'handbook', 'x': 0, 'y': 0, 'deps': ['ferrum.water_wheel'], 'shape': 'octagon',
         'title': 'The Millwright\'s Handbook', 'subtitle': 'Travelboy22\'s water wheels.',
         'desc': ['Create: Millrace adds water wheels of 7, 9 and 11 blocks, and a bearing that turns a wheel you '
                  'build yourself. Bigger wheels turn slower but carry far more load.',
                  'The Millwright\'s Handbook (a book plus any Millrace wheel or the bearing) has the whole story, '
                  'with small tasks of its own.'],
         'guide_page': GUIDE + 'big_wheels',
         'tasks': [{'item': 'book:createmillrace:millwrights_handbook'}]},
        {'key': 'mill_7x7', 'x': 2, 'y': 0, 'deps': ['handbook'],
         'title': 'The Millrace', 'subtitle': 'The mills of Barbegal.',
         'desc': ['The 7x7 wheel: four large water wheels around an andesite casing. A wooden one gives 1,152 '
                  'stress units at 2.67 RPM.', MILL_SPIN],
         'tasks': [{'item': 'createmillrace:water_wheel_7x7'}]},
        {'key': 'mill_turning', 'x': 4, 'y': 0, 'deps': ['mill_7x7'],
         'title': 'It Turns!', 'subtitle': 'A river under the wheel.',
         'desc': ['Set the 7x7 on a sideways axle across a river, low enough that its bottom edge dips into the '
                  'water (the hub three blocks above the surface). The current turns it at full speed. No river? '
                  'A channel of water under it and a waterfall down one side does the same. Tick this when it '
                  'turns.'],
         'tasks': [{'type': 'checkmark'}]},
        {'key': 'mill_9x9', 'x': 4, 'y': -2, 'deps': ['mill_7x7', 'ferrum.wrought_iron'],
         'title': 'Going Bigger', 'desc': ['A 9x9 wheel wraps a 7x7 in large wheels and wrought iron sheets: 2,048 '
                                           'stress units at 2 RPM.'],
         'tasks': [{'item': 'createmillrace:water_wheel_9x9'}]},
        {'key': 'mill_11x11', 'x': 6, 'y': -2, 'deps': ['mill_9x9', 'ingenium.steel'],
         'title': 'The Great Wheel',
         'desc': ['An 11x11 wheel on a steel frame: 3,200 stress units from one river, before you ever burn coal. '
                  'That is more than Create\'s own shafts carry, so lead it away on bronze parts or better.'],
         'tasks': [{'item': 'createmillrace:water_wheel_11x11'}]},
        {'key': 'mill_andesite', 'x': 6, 'y': 0, 'deps': ['mill_turning'], 'optional': True, 'shape': 'heart',
         'title': 'Andesite Fittings',
         'desc': ['Right-click a wheel with andesite alloy to fit it: one and a half times the stress. A 7x7 takes '
                  '8, a 9x9 12, an 11x11 16. Tick this when one is fitted.'],
         'tasks': [{'type': 'checkmark', 'icon': 'create:andesite_alloy'}]},
        {'key': 'mill_copper', 'x': 8, 'y': 0, 'deps': ['mill_andesite'], 'optional': True, 'shape': 'heart',
         'title': 'Copper Fittings',
         'desc': ['Copper sheets double a wheel\'s stress. A 7x7 takes 8 sheets, a 9x9 12, an 11x11 16; a bearing '
                  'wheel takes 4. Tick this when one is fitted.'],
         'tasks': [{'type': 'checkmark', 'icon': 'tfc:metal/sheet/copper'}]},
        {'key': 'mill_brass', 'x': 10, 'y': 0, 'deps': ['mill_copper', 'ingenium.brass'], 'optional': True,
         'shape': 'heart', 'title': 'Brass Fittings',
         'desc': ['Brass sheets triple a wheel\'s stress. A 7x7 takes 8 sheets, a 9x9 12, an 11x11 16. Tick this '
                  'when one is fitted.'],
         'tasks': [{'type': 'checkmark', 'icon': 'create:brass_sheet'}]},
        {'key': 'mill_industrial', 'x': 12, 'y': 0, 'deps': ['mill_brass'], 'optional': True, 'shape': 'heart',
         'title': 'Industrial Iron',
         'desc': ['The strongest fitting: blocks of industrial iron, cut from iron ingots on a stonecutter. Four '
                  'times the stress. A 7x7 takes 2 blocks, a 9x9 3, an 11x11 4. Tick this when one is fitted.'],
         'tasks': [{'type': 'checkmark', 'icon': 'create:industrial_iron_block'}]},
        {'key': 'mill_bearing', 'x': 4, 'y': 2, 'deps': ['mill_turning', 'ingenium.windmill'],
         'title': 'The Water Wheel Bearing',
         'desc': ['A Create water wheel on a windmill bearing. It turns a wheel you build yourself, block by block, '
                  'like a windmill. Right-click it with an empty hand to assemble the wheel in front of it.'],
         'guide_page': GUIDE + 'bearing',
         'tasks': [{'item': 'createmillrace:water_wheel_bearing'}]},
        {'key': 'mill_own', 'x': 6, 'y': 2, 'deps': ['mill_bearing'],
         'title': 'A Wheel of Your Own',
         'desc': ['Build it round: a wheel must fill 70% of its outer edge, with its rim held on at least three '
                  'spokes, one more for every four blocks of reach. A good first one: a round wheel of planks five '
                  'blocks across, with the water ring one block outside it.',
                  'A wheel that breaks a rule assembles but stands still; the goggles say why. Tick this when yours '
                  'turns.'],
         'tasks': [{'type': 'checkmark', 'icon': 'createmillrace:water_wheel_bearing'}]},
        {'key': 'mill_thick', 'x': 8, 'y': 2, 'deps': ['mill_own'], 'optional': True, 'shape': 'heart',
         'title': 'Deeper Wheels',
         'desc': ['Each extra layer of depth adds half again, up to three layers. Thick wheels need water across '
                  'every layer: feed the waterfall from a trough along the top of the side. Tick this when a '
                  'deep wheel turns.'],
         'tasks': [{'type': 'checkmark', 'icon': 'create:super_glue'}]},
    ],
}
