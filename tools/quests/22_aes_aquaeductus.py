# TerraFormaRoma, by Travelboy22. Aes quests for Create: Aquaeductus (Roman water lifting and aqueducts).
# The outlet keeps its default: with nothing that holds fluid under it, it places one water source below.
# That is the pack's one early, fixed way to bring real water uphill; buckets still can't move sources until
# red/blue steel.
EXTEND = {'chapter': 'aes', 'quests': [
    {'key': 'aq_book', 'x': 0, 'y': 11, 'deps': ['start'], 'shape': 'octagon',
     'title': 'De Aquaeductu', 'subtitle': 'Frontinus wrote the book on it.',
     'desc': ['Create: Aquaeductus brings Roman water engineering: channels, cisterns, arches, the noria and '
              'the Archimedes screw. None of it needs Create machinery; a water wheel or a horse can drive the '
              'lifters.', 'Its guide, De Aquaeductu, is a book plus any aqueduct part.'],
     'tasks': [{'type': 'checkmark'}]},
    {'key': 'aq_channel', 'x': 2, 'y': 11, 'deps': ['aq_book'],
     'title': 'Channels', 'desc': ['Brick and mortar channels carry water 32 blocks on the level. Then they '
                                   'need a step down: one channel one block lower, diagonally beside the last. '
                                   'Roman aqueducts fell gently the whole way.'],
     'tasks': [{'item': 'createaquaeductus:aqueduct_channel', 'count': 16}]},
    {'key': 'aq_arch', 'x': 4, 'y': 10, 'deps': ['aq_channel'], 'optional': True, 'shape': 'heart',
     'title': 'Arches', 'desc': ['Carry the channel across a valley on arches.'],
     'tasks': [{'item': 'createaquaeductus:aqueduct_arch', 'count': 8}]},
    {'key': 'aq_cistern', 'x': 4, 'y': 12, 'deps': ['aq_channel'],
     'title': 'The Cistern', 'desc': ['A cistern holds eight buckets and can feed a second lifter, so water '
                                      'can climb in stages.'],
     'tasks': [{'item': 'createaquaeductus:cistern'}]},
    {'key': 'aq_outlet', 'x': 6, 'y': 12, 'deps': ['aq_cistern'],
     'title': 'Outlets', 'desc': ['An outlet pours into whatever stands under it: a barrel, a cistern, a '
                                  'tank or a basin. Over open ground it makes one water source block, and '
                                  'another only when that one is gone: fountains, pools and paddy fields.',
                                  'This is the only way to bring real water uphill before a red or blue steel '
                                  'bucket.'],
     'tasks': [{'item': 'createaquaeductus:aqueduct_outlet'}]},
    {'key': 'aq_noria', 'x': 6, 'y': 10, 'deps': ['aq_channel'],
     'title': 'The Noria', 'subtitle': 'The river lifts itself.',
     'desc': ['A noria is a wheel of pots turned by the current. It needs moving water three blocks below its '
              'hub, and it pours into a channel or tank beside its top.'],
     'tasks': [{'item': 'createaquaeductus:noria'}]},
    {'key': 'aq_screw', 'x': 8, 'y': 11, 'deps': ['aq_channel', 'bronze_anvil'],
     'title': 'The Archimedes Screw',
     'desc': ['Place the head where the water comes out, facing the channel. Click it with screw sections '
              'until they reach the water; it lifts one block up for each block back, up to six. Turn it with '
              'a shaft into the back of the head.'],
     'tasks': [{'item': 'createaquaeductus:archimedes_screw'},
               {'item': 'createaquaeductus:archimedes_screw_segment', 'count': 4}]},
    {'key': 'aq_chain_pump', 'x': 10, 'y': 11, 'deps': ['aq_screw'], 'optional': True, 'shape': 'heart',
     'title': 'The Chain Pump', 'desc': ['A chain pump lifts water straight up through a pipe of discs.'],
     'tasks': [{'item': 'createaquaeductus:chain_pump'}]},
]}
