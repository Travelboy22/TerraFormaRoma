# TerraFormaRoma, by Travelboy22. Firma Fulcra (Travelboy22's mine supports): timber frames and masonry, Aes.
FG = 'tfc:field_guide tfc:'
FF = FG + 'firmafulcra/'

FRAMES = 'firmafulcra:wood/timber_frame/acacia|firmafulcra:wood/timber_frame/ash|firmafulcra:wood/timber_frame/aspen|firmafulcra:wood/timber_frame/birch|firmafulcra:wood/timber_frame/blackwood|firmafulcra:wood/timber_frame/chestnut|firmafulcra:wood/timber_frame/douglas_fir|firmafulcra:wood/timber_frame/hickory|firmafulcra:wood/timber_frame/kapok|firmafulcra:wood/timber_frame/mangrove|firmafulcra:wood/timber_frame/maple|firmafulcra:wood/timber_frame/oak|firmafulcra:wood/timber_frame/palm|firmafulcra:wood/timber_frame/pine|firmafulcra:wood/timber_frame/rosewood|firmafulcra:wood/timber_frame/sequoia|firmafulcra:wood/timber_frame/spruce|firmafulcra:wood/timber_frame/sycamore|firmafulcra:wood/timber_frame/white_cedar|firmafulcra:wood/timber_frame/willow'
BRACES = 'firmafulcra:wood/frame_brace/acacia|firmafulcra:wood/frame_brace/ash|firmafulcra:wood/frame_brace/aspen|firmafulcra:wood/frame_brace/birch|firmafulcra:wood/frame_brace/blackwood|firmafulcra:wood/frame_brace/chestnut|firmafulcra:wood/frame_brace/douglas_fir|firmafulcra:wood/frame_brace/hickory|firmafulcra:wood/frame_brace/kapok|firmafulcra:wood/frame_brace/mangrove|firmafulcra:wood/frame_brace/maple|firmafulcra:wood/frame_brace/oak|firmafulcra:wood/frame_brace/palm|firmafulcra:wood/frame_brace/pine|firmafulcra:wood/frame_brace/rosewood|firmafulcra:wood/frame_brace/sequoia|firmafulcra:wood/frame_brace/spruce|firmafulcra:wood/frame_brace/sycamore|firmafulcra:wood/frame_brace/white_cedar|firmafulcra:wood/frame_brace/willow'
COLUMNS = 'firmafulcra:rock/column/granite|firmafulcra:rock/column/diorite|firmafulcra:rock/column/gabbro|firmafulcra:rock/column/shale|firmafulcra:rock/column/claystone|firmafulcra:rock/column/limestone|firmafulcra:rock/column/conglomerate|firmafulcra:rock/column/dolomite|firmafulcra:rock/column/chert|firmafulcra:rock/column/chalk|firmafulcra:rock/column/rhyolite|firmafulcra:rock/column/basalt|firmafulcra:rock/column/andesite|firmafulcra:rock/column/dacite|firmafulcra:rock/column/quartzite|firmafulcra:rock/column/slate|firmafulcra:rock/column/phyllite|firmafulcra:rock/column/schist|firmafulcra:rock/column/gneiss|firmafulcra:rock/column/marble|firmafulcra:rock/column/tuff'
CAPITALS = 'firmafulcra:rock/capital/granite|firmafulcra:rock/capital/diorite|firmafulcra:rock/capital/gabbro|firmafulcra:rock/capital/shale|firmafulcra:rock/capital/claystone|firmafulcra:rock/capital/limestone|firmafulcra:rock/capital/conglomerate|firmafulcra:rock/capital/dolomite|firmafulcra:rock/capital/chert|firmafulcra:rock/capital/chalk|firmafulcra:rock/capital/rhyolite|firmafulcra:rock/capital/basalt|firmafulcra:rock/capital/andesite|firmafulcra:rock/capital/dacite|firmafulcra:rock/capital/quartzite|firmafulcra:rock/capital/slate|firmafulcra:rock/capital/phyllite|firmafulcra:rock/capital/schist|firmafulcra:rock/capital/gneiss|firmafulcra:rock/capital/marble|firmafulcra:rock/capital/tuff'
ARCHES = 'firmafulcra:rock/arch_stones/granite|firmafulcra:rock/arch_stones/diorite|firmafulcra:rock/arch_stones/gabbro|firmafulcra:rock/arch_stones/shale|firmafulcra:rock/arch_stones/claystone|firmafulcra:rock/arch_stones/limestone|firmafulcra:rock/arch_stones/conglomerate|firmafulcra:rock/arch_stones/dolomite|firmafulcra:rock/arch_stones/chert|firmafulcra:rock/arch_stones/chalk|firmafulcra:rock/arch_stones/rhyolite|firmafulcra:rock/arch_stones/basalt|firmafulcra:rock/arch_stones/andesite|firmafulcra:rock/arch_stones/dacite|firmafulcra:rock/arch_stones/quartzite|firmafulcra:rock/arch_stones/slate|firmafulcra:rock/arch_stones/phyllite|firmafulcra:rock/arch_stones/schist|firmafulcra:rock/arch_stones/gneiss|firmafulcra:rock/arch_stones/marble|firmafulcra:rock/arch_stones/tuff'

EXTEND = {'chapter': 'aes', 'quests': [
    {'key': 'fulcra_frame', 'deps': ['supports'], 'shape': 'heart', 'optional': True,
     'title': 'The Timber Frame', 'subtitle': 'Firma Fulcra.', 'guide_page': FF + 'timber_frame',
     'desc': ['Lumber and a copper rod make timber frame posts, four high, joined by a beam across up to five '
              'blocks. They hold a little more than plain supports: 2 up, 2 down and 5 around.',
              'Diagonal frame braces from post to beam hold rock too, so a gallery needs fewer posts. The '
              'Support Indicator shows what is held.'],
     'tasks': [{'item': FRAMES, 'title': 'Timber frame (any wood)', 'count': 4},
               {'item': BRACES, 'title': 'Frame brace (any wood)', 'count': 2}]},
    {'key': 'fulcra_column', 'deps': ['fulcra_frame'], 'shape': 'heart', 'optional': True,
     'title': 'Column and Capital', 'guide_page': FF + 'masonry',
     'desc': ['Bricks and mortar make column drums; stack them up to eight high and crown them with a capital. '
              'Only the capital holds, but it reaches 4 blocks up: the support for tall chambers and stopes.'],
     'tasks': [{'item': COLUMNS, 'title': 'Column drums (any rock)', 'count': 4},
               {'item': CAPITALS, 'title': 'Capital (any rock)'}]},
    {'key': 'fulcra_arch', 'deps': ['fulcra_column'], 'shape': 'heart', 'optional': True,
     'title': 'The Arch', 'subtitle': 'Rome built on arches.', 'guide_page': FF + 'masonry',
     'desc': ['Use arch stones on the side of a column or capital and a whole arch springs to the next pier in '
              'line, up to seven blocks away. It holds 3 up, 2 down and 5 around.',
              'An arch must stay closed: take out a stone or a pier and it falls as loose bricks.'],
     'tasks': [{'item': ARCHES, 'title': 'Arch stones (any rock)', 'count': 6}]},
]}
