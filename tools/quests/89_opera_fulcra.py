# TerraFormaRoma, by Travelboy22. Chapter: Firma Fulcra (group "opera"): mine supports for every age.
# Replaces the old side quests in 22_aes_fulcra.py, 32_ferrum_fulcra.py and 52_ingenium_fulcra.py.
FF = 'tfc:field_guide tfc:firmafulcra/'
LC = 'patchouli:liber_coloni patchouli:changes/supports'

# Firma Fulcra 1.0.7: 21 TFC rocks; TFC, ArborFirmaCraft and Beneath woods
ROCKS = ['granite', 'diorite', 'gabbro', 'shale', 'claystone', 'limestone', 'conglomerate', 'dolomite', 'chert',
         'chalk', 'rhyolite', 'basalt', 'andesite', 'dacite', 'quartzite', 'slate', 'phyllite', 'schist', 'gneiss',
         'marble', 'tuff']
WOODS = ['acacia', 'araucaria', 'ash', 'aspen', 'baobab', 'beech', 'birch', 'blackwood', 'chestnut', 'crimson',
         'cypress', 'douglas_fir', 'eucalyptus', 'fig', 'ginkgo', 'hevea', 'hickory', 'ipe', 'ironwood', 'kapok',
         'mahoe', 'mahogany', 'mangrove', 'maple', 'oak', 'palm', 'pine', 'rosewood', 'sequoia', 'spruce',
         'sycamore', 'teak', 'tualang', 'warped', 'white_cedar', 'willow']


def _rock(kind):
    return '|'.join(f'firmafulcra:rock/{kind}/{r}' for r in ROCKS)


RUBBLE = _rock('rubble_support')
COLUMNS = _rock('column')
CAPITALS = _rock('capital')
ARCHES = _rock('arch_stones')
FRAMES = '|'.join(f'firmafulcra:wood/timber_frame/{w}' for w in WOODS)

CHAPTER = {
    'key': 'fulcra', 'order': 89, 'group': 'opera', 'icon': 'firmafulcra:wrought_iron_girder',
    'title': 'Firma Fulcra', 'subtitle': 'Holding up the mountain, from rubble to Roman concrete.',
    'quests': [
        # --- Intro ---------------------------------------------------------------------------------------------
        {'key': 'fulcra', 'x': 0, 'y': 0, 'deps': ['aes.supports'], 'shape': 'octagon',
         'title': 'Firma Fulcra', 'subtitle': 'Travelboy22\'s mine supports.',
         'desc': ['A TFC support beam holds the rock 4 blocks around it, its posts stand 3 high and its beams span '
                  '5. Firma Fulcra adds stronger supports for every age: rubble, timber frames, stone columns and '
                  'arches, iron girders, steel trusses and poured Roman concrete.',
                  'They all count as real supports, so collapses respect them just like a timber beam. The Support '
                  'Indicator shows what each one holds. Tick this when you have read the overview.'],
         'guide_page': [LC, FF + 'overview'],
         'tasks': [{'type': 'checkmark', 'icon': 'firmafulcra:rock/rubble_support/granite'}]},
        # --- Aes: rubble ---------------------------------------------------------------------------------------
        {'key': 'rubble', 'x': 2, 'y': -2, 'deps': ['fulcra'],
         'title': 'Rubble Supports', 'subtitle': 'Nothing goes to waste.', 'guide_page': FF + 'rubble',
         'desc': ['Mining leaves you with stacks of loose rock. Three loose rocks of one kind and two mortar, with '
                  'a chisel (it only takes a little wear), make eight rubble supports. They build like wooden ones '
                  '(posts 3 high, beams across up to 5 blocks) and hold the same area: 2 up, 2 down and 4 around.',
                  'Stone does not burn, so rubble is the cheap way to shore up a long tunnel.'],
         'tasks': [{'item': RUBBLE, 'title': 'Rubble support (any rock)', 'count': 16}]},
        # --- Aes: timber frame ---------------------------------------------------------------------------------
        {'key': 'frame', 'x': 2, 'y': 0, 'deps': ['fulcra'],
         'title': 'The Timber Frame', 'subtitle': 'Lumber and copper.', 'guide_page': FF + 'timber_frame',
         'desc': ['Four lumber and a copper rod make four timber frames. Use one on top of a block to raise a post '
                  'up to 4 high, then on the side of a post to fill a beam to the next post, up to 5 blocks away. '
                  'They hold a little more than plain supports: 2 up, 2 down and 5 around.',
                  'Any wood will do, ArborFirmaCraft woods included. Timber burns, except Crimson and Warped wood '
                  'from Beneath.'],
         'tasks': [{'item': FRAMES, 'title': 'Timber frame (any wood)', 'count': 4}]},
        # --- Aes: masonry --------------------------------------------------------------------------------------
        {'key': 'column', 'x': 4, 'y': 2, 'deps': ['frame'],
         'title': 'Column and Capital', 'subtitle': 'Stone on stone.', 'guide_page': FF + 'masonry',
         'desc': ['Four bricks and two mortar make two column drums; stack them up to 8 high. Three bricks, two '
                  'mortar and a drum make a capital to crown the column. Only the capital holds, but it reaches 4 '
                  'blocks up (2 down, 3 around): the support for tall chambers and stopes.'],
         'tasks': [{'item': COLUMNS, 'title': 'Column drums (any rock)', 'count': 4},
                   {'item': CAPITALS, 'title': 'Capital (any rock)'}]},
        {'key': 'arch', 'x': 6, 'y': 2, 'deps': ['column'],
         'title': 'The Arch', 'subtitle': 'Rome built on arches.', 'guide_page': FF + 'masonry',
         'desc': ['Four bricks and a mortar make three arch stones. Use them on the side of a column drum or '
                  'capital and a whole arch springs to the next pier in line, up to 7 blocks away. Piers may be 5 '
                  'high. An arch holds 3 up, 2 down and 5 around.',
                  'An arch must stay closed: take out a stone or a pier and it falls as loose bricks.'],
         'tasks': [{'item': ARCHES, 'title': 'Arch stones (any rock)', 'count': 6}]},
        # --- Ferrum: wrought iron girder ----------------------------------------------------------------------
        {'key': 'girder', 'x': 4, 'y': 0, 'deps': ['frame', 'ferrum.wrought_iron'],
         'title': 'The Iron Girder', 'subtitle': 'Iron does not burn.', 'guide_page': FF + 'wrought_iron_girder',
         'desc': ['A wrought iron double sheet on the anvil gives two girders. Placed on the ground a girder raises '
                  'an iron post up to 4 high; used on the side of a post it spans to the next post up to 9 blocks '
                  'away. It holds 2 up, 2 down and 6 around, enough for a wide gallery.'],
         'tasks': [{'item': 'firmafulcra:wrought_iron_girder', 'count': 6}]},
        # --- Ingenium: steel truss -----------------------------------------------------------------------------
        {'key': 'truss', 'x': 6, 'y': 0, 'deps': ['girder', 'ingenium.steel'],
         'title': 'The Steel Truss', 'subtitle': 'A great hall underground.', 'guide_page': FF + 'steel_truss',
         'desc': ['A steel double sheet on the anvil gives two trusses; a steel double ingot gives a truss shoe. '
                  'Steel posts stand up to 6 high. A truss spans 9 blocks from post to post, or 13 with a shoe set '
                  'on top of each post.',
                  'A truss holds 3 up, 3 down and 8 around: one truss keeps a hall 29 blocks wide standing.'],
         'tasks': [{'item': 'firmafulcra:steel_truss', 'count': 4},
                   {'item': 'firmafulcra:steel_truss_shoe', 'count': 2}]},
        # --- Ingenium: Roman concrete --------------------------------------------------------------------------
        {'key': 'concrete', 'x': 6, 'y': -2, 'deps': ['rubble', 'ingenium.steel'],
         'title': 'Opus Caementicium', 'subtitle': 'Roman concrete.', 'guide_page': FF + 'roman_concrete',
         'desc': ['Mortar, lime, sand and a pozzolana such as wood ash make two dry concrete mix. Three lumber and '
                  'two sticks make two formwork. Stir the mix into a barrel of water: each mix makes 250 mB of '
                  'Roman concrete.'],
         'tasks': [{'item': 'firmafulcra:concrete_mix', 'count': 4}, {'item': 'firmafulcra:formwork', 'count': 4}]},
        {'key': 'vault', 'x': 8, 'y': -2, 'deps': ['concrete'],
         'title': 'The Vault', 'subtitle': 'It needs no posts at all.', 'guide_page': FF + 'roman_concrete',
         'desc': ['Place the formwork, carry a bucket of concrete from the barrel and pour it in. The wet concrete '
                  'takes a day to cure, even while you are away; Jade shows the time left. Cured, it becomes a Roman '
                  'Concrete Vault that holds 4 up, 2 down and 6 around with no posts.',
                  'A vault is for keeps: breaking it leaves nothing. Look at a cured vault to finish this.'],
         'tasks': [{'type': 'observation', 'observe': 'firmafulcra:roman_concrete_vault',
                    'icon': 'firmafulcra:roman_concrete_vault'}]},
    ],
}
