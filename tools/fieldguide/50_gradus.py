# TerraFormaRoma, by Travelboy22. Liber Coloni, category: Create: Gradus.
CATEGORY = {
    'key': 'gradus', 'name': 'Create: Gradus', 'icon': 'creategradus:bronze_shaft',
    'description': 'Travelboy22\'s tiered transmission: every shaft and cog has a speed and load limit.',
    'entries': [
        {'key': 'tiers', 'name': 'Tiered Transmission', 'icon': 'creategradus:bronze_shaft', 'pages': [
            {'title': 'Every Part Has a Tier',
             'text': 'With $(thing)Create: Gradus$(), every shaft, cogwheel, gearbox, belt and chain drive has a '
                     'tier. A network that turns faster than its weakest part allows, or carries more load, '
                     '$(thing)stalls$(), like Create\'s overstress. Nothing breaks: upgrade the weak part and the '
                     'network starts again by itself.'},
            {'title': 'The Tiers',
             'text': '$(li)$(thing)Andesite$() (Create\'s own parts): 64 RPM, 2,048 SU$(li)$(thing)Bronze$(): 96 RPM, '
                     '4,096 SU$(li)$(thing)Wrought iron$(): 128 RPM, 8,192 SU$(li)$(thing)Steel$(): 192 RPM, 16,384 SU'
                     '$(li)$(thing)Black steel$(): 256 RPM, no load limit'},
            {'title': 'How It Is Checked',
             'text': '$(thing)Speed$() is checked on each part, so the fast side of a step-up needs the stronger cog. '
                     '$(thing)Load$() is checked for the whole network, by what the machines actually use: a big '
                     'generator is fine on weak parts until real work is put on it.$(br2)One andesite shaft in a '
                     'steel line holds the whole line to andesite limits.'},
            {'title': 'Reading the Goggles',
             'text': 'Goggles show each part\'s tier, its speed against the limit and the load against the limit; a '
                     'red number is over. A stall says "Transmission overloaded", naming the part and the limit it '
                     'broke. Generators and machines have no tier. Keep heavy generators on metal parts, and split '
                     'networks.'},
        ]},
        {'key': 'parts', 'name': 'Metal Parts', 'icon': 'creategradus:steel_cogwheel', 'pages': [
            {'crafting': 'creategradus:bronze_shaft', 'output': 'creategradus:bronze_shaft',
             'web': 'Two TFC $(item)bronze rods$() in a column give 2 bronze shafts.',
             'text': 'Shafts come from two TFC rods of their metal.'},
            {'title': 'The Rest of the Set',
             'text': '$(li)$(thing)Large cogwheel$(): a shaft and a TFC sheet of the metal.$(li)$(thing)Cogwheel'
                     '$(): a shaft and an ingot.$(li)$(thing)Gearbox$(): four cogwheels around an andesite casing.'
                     '$(br2)Andesite and brass casings work on metal parts and keep their tier. Metal cogs mesh with '
                     'Create\'s own.'},
            {'title': 'Which Metal When',
             'text': 'Bronze is the first step past Create\'s limits and carries a loaded 11x11 water wheel. Wrought '
                     'iron and steel follow the ages; $(thing)black steel$() is the only line strong enough for the '
                     'full output of a steam engine.$(br2)The $(thing)Wright\'s Gradus$() (a book and any metal part) '
                     'and the Ponder scenes explain more.'},
        ]},
    ],
}
