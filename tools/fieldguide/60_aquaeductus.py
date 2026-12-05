# TerraFormaRoma, by Travelboy22. Liber Coloni, category: Create: Aquaeductus.
CATEGORY = {
    'key': 'aquaeductus', 'name': 'Create: Aquaeductus', 'icon': 'createaquaeductus:archimedes_screw',
    'description': 'Travelboy22\'s Roman water works: lifters that raise river water into TFC\'s stone aqueducts.',
    'entries': [
        {'key': 'overview', 'name': 'Roman Water Works', 'icon': 'createaquaeductus:noria', 'pages': [
            {'title': 'De Aquaeductu',
             'text': '$(thing)Create: Aquaeductus$() raises water out of rivers with a noria, an Archimedes screw, a '
                     'chain pump or a bucket chain. They pour into TFC\'s own stone $(l:aquaeductus/aqueducts)'
                     'aqueducts$(), which carry it on. None of it needs a bucket, and the noria needs no Create power '
                     'at all.'},
            {'title': 'Your First Line',
             'text': 'An $(l:aquaeductus/lifters)Archimedes screw$() from the river bank, a TFC aqueduct starting '
                     'just below where it pours, and the line led to your fields. No Create power yet? Start with a '
                     '$(thing)noria$().'},
            {'title': 'Kinds of Water',
             'text': 'River water becomes fresh water; salt water stays salt and hot spring water stays spring '
                     'water. Each cistern and lifter holds one kind at a time, so sea water never spoils a fresh '
                     'line. A river or pond is never used up.'},
        ]},
        {'key': 'lifters', 'name': 'Lifters', 'icon': 'createaquaeductus:archimedes_screw', 'pages': [
            {'title': 'Noria',
             'text': 'A wheel of tubes turned by the river: lifts 5 blocks, no power needed. Its hub goes 3 blocks '
                     'above $(thing)moving$() water (still water won\'t turn it); the wheel is 7 across and needs a '
                     'clear disc. It pours into an aqueduct or tank beside the wheel, one block below its top.'},
            {'spotlight': 'createaquaeductus:archimedes_screw', 'title': 'Archimedes Screw',
             'text': 'Lifts 1 up per 1 back, up to 6. The head pours down a chute into the block in front and one '
                     'down. Right-click it with screw sections to reach the water; a shaft into a side turns it.'},
            {'title': 'Chain Pump and Bucket Chain',
             'text': '$(li)$(thing)Chain pump$(): 1 up per 2 back, up to 8; built like the screw, with troughs.'
                     '$(li)$(thing)Bucket chain$(): straight up, up to 16, the slowest; a column of chain shafts '
                     'under the head. Needs wrought iron.'},
            {'title': 'Water In',
             'text': 'The bottom of a screw or chain pump must sit in or just above water in the world, with at least '
                     'two water blocks around it. Lifters never take water out of a tank. They use about 1 stress '
                     'unit per RPM per block lifted (the bucket chain 1.5).'},
        ]},
        {'key': 'aqueducts', 'name': 'Aqueducts and Wells', 'icon': 'createaquaeductus:aqueduct_well', 'pages': [
            {'title': 'TFC Aqueducts',
             'text': 'TFC\'s stone aqueducts carry water along their whole length from a source at one open end and '
                     'pour it out of the other. A working lifter or noria is that source. While it runs, the line '
                     'stays full and its far end spills water into a pond, a ditch or a barrel; when it stops, the '
                     'line drains. Water beside the line keeps farmland moist.'},
            {'title': 'Cisterns',
             'text': 'A $(thing)cistern$() holds 8 buckets. Lifters and norias pour into it, and a bucket chain '
                     'built down into it lifts its water on. A comparator reads how full it is.'},
            {'spotlight': 'createaquaeductus:aqueduct_well', 'title': 'Aqueduct Well',
             'text': 'The bottom of a bucket chain in an aqueduct line. While the line is full the well fills, and the '
                     'chain lifts that water into a higher aqueduct.'},
            {'title': 'Recipes',
             'text': 'Cisterns and wells are TFC $(item)bricks$() and $(item)mortar$(). The screw and chain pump use '
                     'lumber, bronze sheets and a TFC axle; the noria uses TFC ceramic pots. $(thing)De Aquaeductu$() '
                     '(a book and any machine or cistern) has everything.'},
        ]},
    ],
}
