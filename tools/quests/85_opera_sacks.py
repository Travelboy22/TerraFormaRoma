# TerraFormaRoma, by Travelboy22. Chapter: Sacks 'N Such (group "opera"), added 2026-12-11.
# Sacks 'N Such Community NeoForge Port (syntaxHighlight; original by Traister101), MIT, CurseForge 1666340.
# Recipes checked against the 1.3.0-beta.2 jar. Containers obey TFC item sizes; most pick up what you walk over.

CHAPTER = {
    'key': 'sacks', 'order': 85, 'group': 'opera', 'icon': 'sns:burlap_sack',
    'layout': 'auto',  # x/y computed by quest_layout.py
    'title': "Sacks 'N Such", 'subtitle': 'Baskets, sacks and pouches for the road.',
    'quests': [
        {'key': 'straw_basket', 'x': 0, 'y': 0, 'deps': ['lapidea.straw'], 'shape': 'octagon',
         'title': 'A Straw Basket',
         'desc': ['Straw and thatch, cut to shape with a knife, make a basket: four slots for small things such as '
                  'seeds, loose rocks and ore pieces (sticks are too long). Carried in the inventory, it fills itself with what you pick up. '
                  'Sneak and right-click to open it; hold Shift over it for what it takes.'],
         'tasks': [{'item': 'sns:straw_basket'}],
         'rewards': [{'item': 'tfc:straw', 'count': 16}]},
        {'key': 'burlap_sack', 'x': 2, 'y': 0, 'deps': ['straw_basket', 'aes.side_loom'],
         'title': 'A Burlap Sack',
         'desc': ['Burlap cloth and jute fibre, sewn with a needle: eight slots for small things. It can also be worn '
                  'on the belt.'],
         'tasks': [{'item': 'sns:burlap_sack'}]},
        {'key': 'leather_sack', 'x': 2, 'y': 2, 'deps': ['straw_basket', 'agricultura.leather'],
         'title': 'A Leather Sack',
         'desc': ['Knap leather into strips and into an unfinished sack, then sew them together with jute fibre: '
                  'fewer slots than burlap, but each holds a full stack.'],
         'tasks': [{'item': 'sns:leather_strip', 'count': 2}, {'item': 'sns:leather_sack'}]},
        {'key': 'ore_sack', 'x': 4, 'y': 0, 'deps': ['burlap_sack', 'aes.propick'],
         'title': 'An Ore Sack',
         'desc': ['Reinforced fibre (jute and string), leather and burlap make an ore sack. It has a single slot, but '
                  'that slot holds 512 pieces of ore: the prospector\'s friend.'],
         'tasks': [{'item': 'sns:reinforced_fiber'}, {'item': 'sns:ore_sack'}]},
        {'key': 'seed_pouch', 'x': 4, 'y': 2, 'deps': ['burlap_sack'], 'optional': True, 'shape': 'heart',
         'title': 'A Seed Pouch',
         'desc': ['Fine cloth (silk or wool), burlap and string: 27 slots, for seeds only.'],
         'tasks': [{'item': 'sns:seed_pouch'}]},
        {'key': 'quiver', 'x': 4, 'y': 4, 'deps': ['leather_sack'], 'optional': True, 'shape': 'heart',
         'title': 'A Quiver',
         'desc': ['Knapped from leather. A bow draws its arrows from the quiver.'],
         'tasks': [{'item': 'sns:quiver'}]},
        {'key': 'mob_net', 'x': 6, 'y': 0, 'deps': ['ore_sack'], 'optional': True, 'shape': 'heart',
         'title': 'A Mob Net',
         'desc': ['Five pieces of reinforced fibre in an X. Right-click a small farm animal, such as a chicken, duck or '
                  'rabbit, or a young one, to catch it in the net. Right-click the ground to let it go again.'],
         'tasks': [{'item': 'sns:mob_net'}]},
        {'key': 'lunchbox', 'x': 6, 'y': 2, 'deps': ['leather_sack', 'ferrum.wrought_iron'], 'optional': True,
         'shape': 'heart', 'title': 'A Lunchbox',
         'desc': ['Wrought iron sheets and rods, reinforced fabric from the loom and bound leather strips. Food '
                  'inside keeps better. Sneak and right-click to open it; hold right-click to eat from it.'],
         'tasks': [{'item': 'sns:lunchbox'}]},
        {'key': 'hiking_boots', 'x': 8, 'y': 2, 'deps': ['lunchbox'], 'optional': True, 'shape': 'heart',
         'title': 'Hiking Boots',
         'desc': ['Leather boots with a forged buckle, reinforced fibre and bound leather strips. Plain ones make you a '
                  'little faster and ignore tall grass. Steel toes add a step up over whole blocks, more speed and '
                  'longer wear.'],
         'tasks': [{'item': 'sns:hiking_boots|sns:steel_toe_hiking_boots|sns:black_steel_toe_hiking_boots|'
                            'sns:blue_steel_toe_hiking_boots|sns:red_steel_toe_hiking_boots',
                    'title': 'Any hiking boots'}]},
        {'key': 'frame_pack', 'x': 8, 'y': 0, 'deps': ['ore_sack', 'ingenium.steel'],
         'title': 'A Frame Pack',
         'desc': ['Eight steel rods make a pack frame; reinforced fabric and bound leather strips go around it. '
                  'Eighteen slots that take everything up to large, worn on the back.'],
         'tasks': [{'item': 'sns:frame_pack'}]},
        {'key': 'horseshoes', 'x': 10, 'y': 0, 'deps': ['frame_pack'], 'optional': True, 'shape': 'heart',
         'title': 'Horseshoes',
         'desc': ['Forge four steel horseshoes on the anvil and put them together. A horse wearing them runs faster.'],
         'tasks': [{'item': 'sns:metal/horseshoes/steel|sns:metal/horseshoes/black_steel|'
                            'sns:metal/horseshoes/blue_steel|sns:metal/horseshoes/red_steel',
                    'title': 'Any horseshoes'}]},
    ],
}
