# TerraFormaRoma, by Travelboy22. Liber Coloni, category: Create: Aquaeductus.
CATEGORY = {
    'key': 'aquaeductus', 'name': 'Create: Aquaeductus', 'icon': 'createaquaeductus:aqueduct_channel',
    'description': 'Travelboy22\'s Roman water works: lifters that raise river water, and channels that carry it.',
    'entries': [
        {'key': 'overview', 'name': 'Roman Water Works', 'icon': 'createaquaeductus:aqueduct_channel', 'pages': [
            {'title': 'De Aquaeductu',
             'text': '$(thing)Create: Aquaeductus$() raises water out of rivers with a noria, an Archimedes screw, a '
                     'chain pump or a bucket chain, and carries it in stone channels, over arches, into cisterns and '
                     'out of outlets. None of it needs a bucket, and the noria needs no Create power at all.'},
            {'title': 'Your First Line',
             'text': 'An $(l:aquaeductus/lifters)Archimedes screw$() from the river bank up to a channel, channels '
                     'along the hillside, and an $(thing)outlet$() at the end. The outlet fills a barrel, or makes a '
                     'pool if nothing is under it. No Create power yet? Start with a $(thing)noria$().'},
            {'title': 'Kinds of Water',
             'text': 'River water becomes fresh water; salt water stays salt and hot spring water stays spring '
                     'water. Each channel, cistern and lifter holds one kind at a time, so keep sea water and drinking '
                     'water in separate lines. A river or pond is never used up.'},
        ]},
        {'key': 'lifters', 'name': 'Lifters', 'icon': 'createaquaeductus:archimedes_screw', 'pages': [
            {'title': 'Noria',
             'text': 'A wheel of pots turned by the river: lifts 6 blocks, 10 mB per tick, no power needed. Its hub '
                     'goes 3 blocks above $(thing)moving$() water (still water won\'t turn it); the wheel is 7 across '
                     'and needs a clear disc. Pots empty 3 blocks above the hub into a channel or tank beside it.'},
            {'spotlight': 'createaquaeductus:archimedes_screw', 'title': 'Archimedes Screw',
             'text': 'Lifts 1 up per 1 back, up to 6. Place the head where water comes out, then right-click it with '
                     'screw sections to extend down to the water. A shaft drives it from behind.'},
            {'title': 'Chains and Buckets',
             'text': '$(li)$(thing)Chain pump$(): 1 up per 2 back, up to 8; built like the screw, with troughs, '
                     'shafts in the sides of the head.$(li)$(thing)Bucket chain$(): straight up, up to 16, the '
                     'slowest; a column of chain shafts under the head. Needs wrought iron.'},
            {'title': 'Water In',
             'text': 'The bottom of a lifter must sit in or just above water, with at least two water blocks around '
                     'it. Lifters use about 1 stress unit per RPM per block lifted (the bucket chain 1.5). To go '
                     'higher, let one lifter pour into a cistern and stand the next beside it.'},
        ]},
        {'key': 'aqueducts', 'name': 'Channels and Outlets', 'icon': 'createaquaeductus:aqueduct_outlet', 'pages': [
            {'title': 'Channels',
             'text': 'Water runs $(item)32 blocks$() along a level channel. Then it needs a step down: the next '
                     'channel one block lower, diagonally beside the last, and it runs another 32. Channels pour into '
                     'tanks beside them, and buckets work on them.'},
            {'title': 'Arches and Cisterns',
             'text': 'An $(thing)arch$() spans a one-block gap; two side by side span two. A wrench changes its '
                     'shape. A $(thing)cistern$() holds 8 buckets, and a comparator reads it.'},
            {'title': 'Outlets Make Sources',
             'text': 'An $(thing)outlet$() fills whatever is under it: barrel, cistern, tank or basin. With nothing '
                     'under it, it makes $(thing)a real water source$() and keeps it full: fountains, pools, paddy '
                     'fields. Before a red or blue steel bucket, this is the only way to bring real water uphill.'},
            {'title': 'Recipes',
             'text': 'Channels, arches and cisterns are TFC $(item)bricks$() and $(item)mortar$(); an outlet is a '
                     'channel and a copper sheet. The screw and chain pump use lumber, bronze sheets and a TFC axle; '
                     'the noria uses TFC ceramic pots. $(thing)De Aquaeductu$() (a book and any piece) has '
                     'everything.'},
        ]},
    ],
}
