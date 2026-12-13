# TerraFormaRoma, by Travelboy22. Side quests for Ferrum (Iron Age). Optional, heart-shaped.
WOODS_ALL = ('acacia', 'araucaria', 'ash', 'aspen', 'baobab', 'beech', 'birch', 'blackwood', 'chestnut', 'cypress', 'douglas_fir', 'eucalyptus', 'fig', 'ginkgo', 'hevea', 'hickory', 'ipe', 'ironwood', 'kapok', 'mahoe', 'mahogany', 'mangrove', 'maple', 'oak', 'palm', 'pine', 'rosewood', 'sequoia', 'spruce', 'sycamore', 'teak', 'tualang', 'white_cedar', 'willow')  # every wood TerraFirmaFurniture makes chairs in

EXTEND = {'chapter': 'ferrum', 'quests': [
    {'key': 'side_auto_ride', 'x': 6, 'y': 9, 'deps': ['via_romana'], 'shape': 'circle', 'optional': True,
     'title': 'Via Equina', 'subtitle': 'Let the horse find the way.',
     'desc': ['On a horse, on one of your roads, press the Auto Ride key (default G). The horse follows the road '
              'network on its own; at a fork, look the way you want to go. Ideal for long trips with a supply '
              'cart in tow.'],
     'tasks': [{'type': 'checkmark'}]},
    {'key': 'side_horse_armour', 'x': 8, 'y': 9, 'deps': ['iron_anvil'], 'shape': 'heart', 'optional': True,
     'title': 'Barding', 'desc': ['Armour for your horse: it pulls your carts and carries you along the roads.'],
     'tasks': [{'item': 'tfc:metal/horse_armor/bronze|tfc:metal/horse_armor/wrought_iron'}]},
    {'key': 'side_furniture', 'x': 10, 'y': 9, 'deps': ['iron_anvil'], 'shape': 'heart', 'optional': True,
     'title': 'Furnishing a Domus', 'subtitle': 'A house, not a hut.',
     'desc': ['TerraFirmaFurniture adds chairs, tables, shelves and counters in every TFC wood. A Roman house '
              'had a triclinium: three couches around a table.'],
     'tasks': [{'item': '|'.join(f'tff:{w}_chair' for w in WOODS_ALL), 'title': 'Any chair', 'count': 3}]},
    {'key': 'side_glass', 'x': 12, 'y': 9, 'deps': ['bloom'], 'shape': 'heart', 'optional': True,
     'title': 'Glassblowing', 'guide_page': 'tfc:field_guide tfc:crafting/glassworking',
     'desc': ['Craft sand, lime and soda ash into a glass batch. Heat it on a blowpipe and work it into windows, '
              'bottles and jars.'],
     'tasks': [{'item': 'tfc:blowpipe|tfc:ceramic_blowpipe_with_glass|tfc:blowpipe_with_glass'},
               {'item': 'tfc:silica_glass_bottle|tfc:hematitic_glass_bottle|tfc:olivine_glass_bottle|tfc:volcanic_glass_bottle'}]},
    {'key': 'side_glass_press', 'x': 14, 'y': 9, 'deps': ['side_glass'], 'shape': 'heart', 'optional': True,
     'title': 'The Glass Workshop', 'subtitle': 'Glass by the crate, as Alexandria made it.',
     'desc': ['The Glass Press (TFC Glass Workshop) presses hot glass batches into blocks, panes, bottles, jars '
              'and lenses in a mould. Power it from the top with an axle; iron and steel moulds last forever, '
              'ceramic ones can crack.'],
     'tasks': [{'item': 'tfc_glass_workshop:glass_press'}]},
    {'key': 'side_quench', 'x': 4, 'y': 9, 'deps': ['iron_anvil'], 'shape': 'heart', 'optional': True,
     'title': 'Quench and Temper', 'subtitle': 'The secret of the Noric sword.',
     'desc': ['A perfectly forged steel tool head can be heat-treated (TFC Heat Treatment). Heat it to 700-800 °C '
              'and drop it in a cauldron of water to quench it, then warm it slowly to 250 °C to temper it. The '
              'closer to 800 °C without going over, the better: above 800 °C it cracks and is only good for scrap.',
              'Steel armour can be quenched too.'],
     'tasks': [{'type': 'checkmark'}]},
]}
