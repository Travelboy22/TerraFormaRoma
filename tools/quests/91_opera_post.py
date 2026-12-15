# TerraFormaRoma, by Travelboy22. Chapter: Firma Post (group "opera"): mailboxes, post boxes, letters and parcels.
# Replaces iter.cursus_publicus in 47_iter.py.
FG = 'tfc:field_guide tfc:firmapost/'
LC = 'patchouli:liber_coloni patchouli:province/travel'
WOOD_MAILBOXES = '|'.join('firmapost:mailbox/' + w for w in (
    'acacia', 'araucaria', 'ash', 'aspen', 'baobab', 'beech', 'birch', 'blackwood', 'chestnut', 'crimson', 'cypress', 'douglas_fir', 'eucalyptus', 'fig', 'ginkgo', 'hevea', 'hickory', 'ipe', 'ironwood', 'kapok', 'mahoe', 'mahogany', 'mangrove', 'maple', 'oak', 'palm', 'pine', 'rosewood', 'sequoia', 'spruce', 'sycamore', 'teak', 'tualang', 'warped', 'white_cedar', 'willow'))
WOOD_POST_BOXES = WOOD_MAILBOXES.replace('firmapost:mailbox/', 'firmapost:post_box/')

CHAPTER = {
    'key': 'post', 'order': 91, 'group': 'opera', 'icon': 'firmapost:mailbox/oak',
    'title': 'Firma Post', 'subtitle': 'The cursus publicus: letters and parcels between neighbours.',
    'quests': [
        {'key': 'start', 'x': 0, 'y': 0, 'deps': ['aes.bronze_anvil'], 'shape': 'octagon', 'size': 1.5,
         'title': 'Cursus Publicus', 'subtitle': 'Travelboy22\'s imperial post.',
         'guide_page': [FG + 'roman_boxes', LC],
         'desc': ['Firma Post (a fork of MrCrayfish\'s Mighty Mail) adds mailboxes that receive mail and post boxes '
                  'that send it. The first you can make are Roman ones of stone: six bricks of one rock around a '
                  'bronze ingot make a Roman mailbox, one for every rock.',
                  'Place it outside your house and give it a name; that is the name senders see. To rename it later, '
                  'sneak and use it with an empty hand. Only the owner can.'],
         'tasks': [{'item': '#firmapost:mailboxes', 'title': 'Any mailbox'}]},
        {'key': 'post_box', 'x': 2, 'y': 0, 'deps': ['start'],
         'title': 'The Post Box', 'subtitle': 'Where mail is sent from.', 'guide_page': FG + 'post_box',
         'desc': ['Seven bricks of one rock around a bronze sheet make a Roman post box, shaped like a small altar. '
                  'Use it and the left side lists every mailbox in the world; type to search, or put @ before a '
                  'player\'s name to find their boxes.'],
         'tasks': [{'item': '#firmapost:post_boxes', 'title': 'Any post box'}]},
        {'key': 'letter', 'x': 4, 'y': 0, 'deps': ['post_box'],
         'title': 'A Letter', 'subtitle': 'Ave, amice.', 'guide_page': FG + 'letters_and_parcels',
         'desc': ['Pick a mailbox, write your message in the box at the top, put a sheet of paper in the side slot '
                  'and press send. Mail arrives at once, and the flag on the mailbox goes up; opening the box takes '
                  'it down.',
                  'Use a letter to read it. Send one to your own mailbox to try it out.'],
         'tasks': [{'item': 'firmapost:letter'}]},
        {'key': 'parcel', 'x': 6, 'y': 0, 'deps': ['letter'],
         'title': 'A Parcel', 'guide_page': FG + 'letters_and_parcels',
         'desc': ['Put up to six stacks in the parcel slots and burlap cloth in the side slot instead of paper: they '
                  'go out as a parcel, with your message as a note. Use a parcel to unwrap it; the goods go into '
                  'your inventory and the note comes out as a letter.',
                  'Things that hold other items, such as vessels, barrels or other parcels, cannot be posted. A full '
                  'mailbox (nine slots) keeps up to 18 more waiting until there is room.'],
         'tasks': [{'item': 'firmapost:parcel'}]},
        {'key': 'wooden', 'x': 2, 'y': 2, 'deps': ['post_box', 'ferrum.iron_anvil'],
         'title': 'Timber and Iron', 'subtitle': 'A box for every wood.', 'guide_page': FG + 'mailbox',
         'desc': ['With wrought iron come wooden boxes in every wood. Six lumber of one wood around a wrought '
                  'iron ingot make a mailbox; seven lumber and a wrought iron sheet make a post box. They work the '
                  'same as the Roman ones.'],
         'tasks': [{'item': WOOD_MAILBOXES, 'title': 'Any wooden mailbox'},
                   {'item': WOOD_POST_BOXES, 'title': 'Any wooden post box'}]},
        {'key': 'signal', 'x': 4, 'y': 2, 'deps': ['letter'], 'shape': 'heart', 'optional': True,
         'title': 'You Have Mail',
         'desc': ['A mailbox gives a comparator signal while mail is in it. Run a comparator from your mailbox to a '
                  'lamp or bell inside the house. Tick this when it works.'],
         'tasks': [{'type': 'checkmark', 'icon': 'minecraft:comparator'}]},
    ],
}
