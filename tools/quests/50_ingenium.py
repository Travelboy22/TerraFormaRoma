# TerraFormaRoma, by Travelboy22. Chapter: Ingenium (Roman Engineering, steel age), group "ages".
FG = 'tfc:field_guide tfc:'

CHAPTER = {
    'key': 'ingenium', 'order': 50, 'group': 'ages', 'icon': 'create:water_wheel',
    'layout': 'auto',  # x/y computed by quest_layout.py
    'title': 'Ingenium',
    'subtitle': 'Roman engineering: steel, aqueducts, mills, presses and the first automation.',
    'quests': [
        # --- Steel --------------------------------------------------------------------------------
        {'key': 'start', 'x': 0, 'y': 0, 'deps': ['ferrum.end'], 'shape': 'octagon', 'size': 1.5,
         'title': 'Fire Clay', 'guide_page': FG + 'metalworking/fire_clay',
         'desc': ['Steel needs heat no bloomery reaches. Kaolinite powder, graphite powder and clay make fire clay; '
                  'fire clay makes fire bricks and a crucible.'],
         'tasks': [{'item': 'tfc:fire_clay', 'count': 8}]},
        {'key': 'blast_furnace', 'x': 2, 'y': 0, 'deps': ['start'],
         'title': 'The Blast Furnace', 'guide_page': FG + 'metalworking/blast_furnace',
         'desc': ['A crucible wrapped in eight wrought iron double sheets makes the blast furnace block. Build a '
                  'chimney on top from reinforced fire bricks (a fire brick block and a wrought iron sheet each), 8 per '
                  'layer, around an empty centre. Feed it ore, flux and charcoal, and blow it with bellows through a '
                  'tuyere: it gives pig iron.'],
         'tasks': [{'item': 'tfc:blast_furnace'}, {'item': 'tfc:reinforced_fire_bricks', 'count': 8}]},
        {'key': 'pig_iron', 'x': 4, 'y': 0, 'deps': ['blast_furnace'],
         'title': 'Pig Iron', 'tasks': [{'item': 'tfc:metal/ingot/pig_iron', 'count': 4}]},
        {'key': 'steel', 'x': 6, 'y': 0, 'deps': ['pig_iron'],
         'title': 'Steel', 'guide_page': FG + 'metalworking/steel',
         'desc': ['Hammer pig iron on the anvil into high carbon steel, then into steel.'],
         'tasks': [{'item': 'tfc:metal/ingot/steel', 'count': 14}]},
        {'key': 'steel_propick', 'x': 8, 'y': -2, 'deps': ['steel'],
         'shape': 'heart', 'optional': True,
         'title': 'A Wider Survey', 'guide_page': 'patchouli:liber_coloni patchouli:changes/prospecting',
         'desc': ['Better metal, wider column: a steel prospector\'s pick surveys 7x7 blocks down to bedrock, black '
                  'steel 9x9, red or blue steel 11x11. One survey now covers a whole vein.'],
         'tasks': [{'item': 'tfc:metal/propick/steel'}]},
        {'key': 'steel_anvil', 'x': 8, 'y': 0, 'deps': ['steel'], 'shape': 'gear', 'size': 2.0,
         'title': 'The Steel Anvil', 'subtitle': 'Tier IV.',
         'tasks': [{'item': 'tfc:metal/anvil/steel'}]},
        # --- Water: aqueducts and pumps -----------------------------------------------------------
        {'key': 'aqueduct', 'x': 2, 'y': 3, 'deps': ['ferrum.end'], 'shape': 'octagon',
         'title': 'Aqua', 'guide_page': FG + 'food/aqueducts',
         'subtitle': 'Water goes where you tell it.',
         'desc': ['Stone aqueducts carry water across valleys to fields, mills and towns. Build one that '
                  'brings water from a spring or river to your farm.',
                  'Create: Aquaeductus (in Aes) goes further: its lifters raise river water uphill into these '
                  'aqueducts, and a running lifter keeps the whole line full.'],
         'tasks': [{'item': '#tfc:aqueducts', 'count': 16}]},
        {'key': 'pipes', 'x': 4, 'y': 3, 'deps': ['aqueduct'],
         'title': 'Pipes', 'desc': ['Copper fluid pipes carry water, oil and wine where an open channel '
                                    'cannot go.'],
         'tasks': [{'item': 'create:fluid_pipe', 'count': 16}, {'item': 'create:fluid_tank'}]},
        {'key': 'pump', 'x': 6, 'y': 3, 'deps': ['pipes', 'steel'],
         'title': 'The Mechanical Pump', 'desc': ['A pump with a steel heart lifts water uphill. Water wheels turn it; it pushes water through pipes '
                                                  'into tanks and machines.'],
         'tasks': [{'item': 'create:mechanical_pump'}]},
        {'key': 'sprinkler', 'x': 8, 'y': 3, 'deps': ['pump', 'agricultura.greenhouse'], 'any_dep': False,
         'title': 'Irrigation', 'subtitle': 'Rain on demand.',
         'desc': ['A Firmalife sprinkler waters a 5x5 patch below it. Feed it through Firmalife copper pipes from a '
                  'pumping station over water, or from an irrigation tank: the greenhouse waters itself.'],
         'tasks': [{'item': 'firmalife:sprinkler', 'count': 4}]},
        # --- Wind, brass and mechanisms ------------------------------------------------------------
        {'key': 'windmill', 'x': 4, 'y': 6, 'deps': ['ferrum.end'], 'shape': 'heart', 'optional': True,
         'title': 'Windmills', 'desc': ['Sails on a windmill bearing turn where no river flows.'],
         'tasks': [{'item': 'create:windmill_bearing'}, {'item': 'create:white_sail', 'count': 8}]},
        {'key': 'brass', 'x': 6, 'y': 6, 'deps': ['ferrum.end'],
         'title': 'Brass', 'desc': ['Copper and zinc, nine parts to one. Brass makes the precise parts: '
                                    'casings, hands, mechanisms.'],
         'tasks': [{'item': 'tfc:metal/ingot/brass', 'count': 8}]},
        {'key': 'brass_casing', 'x': 8, 'y': 6, 'deps': ['brass'],
         'title': 'Brass Casing', 'tasks': [{'item': 'create:brass_casing', 'count': 4}]},
        {'key': 'electron_tube', 'x': 8, 'y': 8, 'deps': ['brass'],
         'title': 'Rose Quartz', 'desc': ['A gem (opal, amethyst or ruby) soaked with redstone gives rose '
                                          'quartz; polished with sand paper and set in iron it makes an '
                                          'electron tube.'],
         'tasks': [{'item': 'create:electron_tube', 'count': 2}]},
        {'key': 'crafter', 'x': 10, 'y': 7, 'deps': ['brass_casing', 'electron_tube'], 'shape': 'octagon',
         'title': 'The Mechanical Crafter', 'desc': ['Mechanical crafters build Steam Powered\'s heavy engines and can work as machines in your officina.'],
         'tasks': [{'item': 'create:mechanical_crafter', 'count': 9}]},
        {'key': 'deployer', 'x': 10, 'y': 9, 'deps': ['electron_tube'], 'shape': 'heart', 'optional': True,
         'title': 'The Deployer', 'tasks': [{'item': 'create:deployer'}]},
        # --- Heat and the mixer ----------------------------------------------------------------------
        {'key': 'fornax', 'x': 10, 'y': 3, 'deps': ['steel', 'brass'],
         'title': 'The Fornax', 'subtitle': 'Fire on command.',
         'desc': ['Five fire bricks, two wrought iron sheets, a wrought iron grate and charcoal make a fornax: a burner '
                  'you feed with fuel. It heats the basin for alloys and the olive press line.'],
         'tasks': [{'item': 'create:blaze_burner'}]},
        {'key': 'mixer', 'x': 12, 'y': 3, 'deps': ['fornax'],
         'title': 'The Mixer', 'desc': ['A mixer over a heated basin makes TFC brass in bulk and boils olive '
                                        'paste into olive oil water.'],
         'tasks': [{'item': 'create:mechanical_mixer'}, {'item': 'create:basin'}]},
        {'key': 'oil_line', 'x': 12, 'y': 5, 'deps': ['mixer'], 'shape': 'heart', 'optional': True,
         'title': 'The Olive Press Line',
         'desc': ['Olive paste and water in a heated basin under a mixer boil into olive oil water. Fill a bucket from the basin, then tick this off.'],
         'tasks': [{'type': 'checkmark', 'icon': 'tfc:wooden_bucket'}]},
        {'key': 'saw', 'x': 12, 'y': 1, 'deps': ['steel_anvil'], 'shape': 'heart', 'optional': True,
         'title': 'Sawmill', 'desc': ['A mechanical saw cuts logs into lumber by the stack. A log comes off stripped first, with its bark; '
                                      'put the stripped log through again for eight lumber.'],
         'tasks': [{'item': 'create:mechanical_saw'}]},
        # --- Capstone ---------------------------------------------------------------------------------
        {'key': 'end', 'x': 14, 'y': 5, 'deps': ['steel_anvil', 'sprinkler', 'crafter', 'mixer'], 'shape': 'gear', 'size': 2.0,
         'title': 'Pax et Ingenium',
         'subtitle': 'The province works.',
         'desc': ['Water flows where you want it, mills grind, presses press. Now the goods must move: '
                  'black steel, steam and the railway. On to Vapor.'],
         'tasks': [{'type': 'checkmark'}]},
    ],
}
