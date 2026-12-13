# TerraFormaRoma, by Travelboy22. Liber Coloni, category: Create in TFC.
CATEGORY = {
    'key': 'create', 'name': 'Create in TFC', 'icon': 'create:cogwheel',
    'description': 'How Create fits a TFC world: its first parts, power from horses, water, wind and steam.',
    'entries': [
        {'key': 'first_parts', 'name': 'Your First Machines', 'icon': 'create:andesite_alloy', 'pages': [
            {'title': 'When Create Starts',
             'text': 'Create arrives in the $(thing)Iron Age$() (the Ferrum quests). Its first parts need only tin, '
                     'flux and loose andesite; the water wheel, basin and press need wrought iron.'},
            {'spotlight': 'create:andesite_alloy', 'title': 'Andesite Alloy',
             'text': '4 $(item)loose andesite$() + a $(item)tin ingot$() + $(item)flux$() give 4 alloy. A mixer makes '
                     '6 from the same rock and tin, without flux.'},
            {'title': 'Pricier Parts',
             'text': '$(li)$(thing)Shafts$(): 2 alloy give 4 (Create gives 8).$(li)$(thing)Andesite casing$(): alloy '
                     'on a stripped log, as in Create.$(li)$(thing)Millstone$(): built around a TFC '
                     '$(item)quern$().$(li)$(thing)Water wheel$(): lumber and wrought iron rods around a shaft.'
                     '$(li)$(thing)Basin$(): alloy around a wrought iron sheet.$(li)$(thing)Press$(): shaft, casing '
                     'and a wrought iron double ingot.'},
            {'crafting': 'terraforma:create/millstone', 'output': 'create:millstone',
             'web': 'A $(item)cogwheel$() over an $(item)andesite casing$() over a TFC $(item)quern$().'},
        ]},
        {'key': 'power', 'name': 'Horse, Water and Wind', 'icon': 'createhorsepower:horse_crank', 'pages': [
            {'spotlight': 'createhorsepower:horse_crank', 'title': 'The Horse Crank',
             'text': 'Lead a horse, donkey, mule, cow, yak or another work animal to it and it walks in circles. '
                     'It needs a ring of path under its feet: soil, grass path or gravel (paths are faster). '
                     'Take power from a cogwheel beside it or a shaft below it, never from on top. Clicking the '
                     'crank with an item unhitches the animal.'},
            {'title': 'Horse Crank Recipe',
             'text': 'A fence on top, a cogwheel in the middle and three raw stone at the bottom. (The mod\'s own '
                     'recipe doesn\'t load on 1.21, so the pack gives it this one.)'},
            {'title': 'Water Wheels',
             'text': 'Create\'s water wheel and large water wheel work as usual. For far more power from one river, '
                     'build a $(l:millrace/big_wheels)big Millrace wheel$() (7x7, 9x9, 11x11) or a wheel of your own '
                     'on a $(l:millrace/bearing)Water Wheel Bearing$().'},
            {'title': 'Wind',
             'text': 'Windmills come with the Ingenium age: a windmill bearing and at least 8 sails.'},
            {'title': 'Mind the Gradus Limits',
             'text': 'Create\'s own shafts, cogs, gearboxes and belts carry at most $(item)64 RPM$() and '
                     '$(item)2,048 stress units$() per network. A loaded big wheel needs metal parts: see '
                     '$(l:gradus/tiers)Create: Gradus$().'},
        ]},
        {'key': 'steam', 'name': 'Fornax and Steam', 'icon': 'create:blaze_burner', 'pages': [
            {'spotlight': 'create:blaze_burner', 'title': 'The Fornax',
             'text': 'TFC worlds have no blazes, so Create\'s blaze burner is the $(thing)Fornax$(): a brick firebox '
                     'you feed with fuel.'},
            {'crafting': 'terraforma:create/fornax', 'output': 'create:blaze_burner',
             'web': 'Top: wrought iron sheet, wrought iron grate, wrought iron sheet. Middle: fire brick, charcoal, fire '
                    'brick. Bottom: three fire bricks.'},
            {'title': 'Boilers',
             'text': 'A lit $(thing)Fornax$() under a boiler gives full heat. A lit TFC $(item)firepit$(), '
                     '$(item)charcoal forge$() or $(item)grill$() gives a little, like a passive heater. Feed '
                     'charcoal: TFC coal is not furnace fuel.'},
            {'title': 'Steam Is a Vapor Machine',
             'text': 'The Create $(thing)steam engine$() needs a $(item)black steel sheet$(), andesite alloy and a '
                     'copper block. The $(thing)Steam Powered$() engines (bronze, cast iron, steel) are built on the '
                     '$(item)mechanical crafter$() around a Create steam engine. There is no electricity: the '
                     'alternator is removed.'},
        ]},
        {'key': 'brass', 'name': 'Brass and Electron Tubes', 'icon': 'create:electron_tube', 'pages': [
            {'title': 'Brass',
             'text': 'Make brass the TFC way (copper and zinc in a crucible, 9 to 1), or in a heated mixer: 9 copper '
                     'and 1 zinc ingot give 10 brass ingots.'},
            {'title': 'Electron Tubes',
             'text': 'TFC has no nether quartz. $(item)Rose quartz$() is an $(item)opal$(), $(item)amethyst$() or '
                     '$(item)ruby$() with four redstone. Polish it with sand paper (TFC white or yellow sand works) '
                     'and set it in iron for an $(thing)electron tube$().'},
            {'title': 'Pumps and Crafters',
             'text': 'The $(thing)mechanical pump$() needs a $(item)steel sheet$(). Create recipes that asked for a '
                     'crafting table, such as the mechanical crafter, take a TFC workbench.'},
        ]},
        {'key': 'trains', 'name': 'Create Trains', 'icon': 'create:railway_casing', 'pages': [
            {'title': 'The Big Railway',
             'text': 'Create trains are the great step of the $(thing)Vapor$() age. $(item)Railway casing$() is brass '
                     'casing with a $(item)black steel sheet$(), so stations, controls and bogeys wait for black '
                     'steel.$(br2)Track sleepers are TFC smooth stone slabs, joined with zinc nuggets.'},
            {'title': 'Assembling a Train',
             'text': 'Open the $(item)station$() and enter assembly mode. Use $(item)train casing$() on the '
                     'highlighted track beside it to make a bogey, then build the carriage on top with '
                     '$(item)train controls$() facing away from the station.$(br2)A bogey only holds what is glued to '
                     'it: cover the bogey and everything above it with $(item)super glue$(), then assemble.'},
            {'title': 'Schedules and Rails',
             'text': 'A Create $(item)schedule$() is 2 paper and black dye. Steam \'n\' Rails adds smokestacks, '
                     'locometal and semaphores; most of its track types need vanilla wood slabs, so use plain Create '
                     'track.$(br2)Before Create trains, $(l:railways/overview)Traveler\'s Railways$() runs on ordinary '
                     'rails from the Iron Age.'},
        ]},
    ],
}
