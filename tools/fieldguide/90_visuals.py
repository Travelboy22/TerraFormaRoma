# TerraFormaRoma, by Travelboy22. Liber Coloni, category: Visuals and Performance.
CATEGORY = {
    'key': 'visuals', 'name': 'Visuals and Performance', 'icon': 'minecraft:spyglass',
    'description': 'Distant Horizons, the shader packs and which to pick, and settings worth knowing.',
    'entries': [
        {'key': 'distant', 'name': 'Distant Horizons', 'icon': 'minecraft:spyglass', 'pages': [
            {'title': 'Seeing Far',
             'text': '$(thing)Distant Horizons$() draws simplified terrain far past the normal view distance. The '
                     'pack sets it to reach $(item)2,048 blocks$() (128 chunks) and to use 4 background threads, '
                     'leaving CPU for TFC. Normal view distance is 10 chunks and simulation distance 8: the distant '
                     'terrain covers the rest.'},
            {'title': 'Tuning It',
             'text': 'Its options button is in Video Settings. On a weaker PC, lower its render distance or quality; '
                     'on a strong one, raise them. A one-time chat note warns that pre-generating with Chunky can '
                     'leave holes in the distant terrain.'},
            {'title': 'On a Server',
             'text': 'When the server runs Distant Horizons too (the pack\'s server should), you don\'t have to '
                     'explore to see far: the server sends you the distant terrain it already has, generates more '
                     'for you, and sends changes other players make as they happen. The pack lets a server do this '
                     'up to 256 chunks around each player.'},
        ]},
        {'key': 'shaders', 'name': 'Shader Packs', 'icon': 'minecraft:glass', 'pages': [
            {'title': 'Four Packs, Tuned',
             'text': 'Shaders run through $(thing)Iris$(). Press $(item)K$() to turn shaders on or off and $(item)O$() to pick a pack (or Options, Video Settings, '
                     '$(item)Shader Packs$()). Each comes with settings tuned for TFC\'s dense forests; all four draw '
                     'Distant Horizons terrain too.'},
            {'title': 'Which One?',
             'text': '$(li)$(thing)Visual Vibrance$() (default): a Vibrant Visuals look with blocky, pixel-aligned '
                     'shadows that fit Minecraft.$(li)$(thing)Complementary Reimagined$(): balanced.'
                     '$(li)$(thing)Complementary Unbound$(): the best looks, for strong graphics cards.'
                     '$(li)$(thing)MakeUp Ultra Fast$(): for weaker PCs.'},
            {'title': 'Good to Know',
             'text': 'The Complementary packs have pixelated shadows and light turned on to match. Only MakeUp knows '
                     'TFC\'s plants, so they sway only there. If frames drop, try MakeUp, or turn shaders off in the '
                     'same menu.'},
        ]},
        {'key': 'performance', 'name': 'Performance Notes', 'icon': 'minecraft:clock', 'pages': [
            {'title': 'Slow Start, Smooth Play',
             'text': 'The game takes a minute or more to reach the title screen: mods load one at a time, which stops '
                     'a rare Create crash. Java uses the ZGC garbage collector, which avoids stutter with Distant '
                     'Horizons. Sodium, ModernFix, FerriteCore, ImmediatelyFast and Entity Culling do the rest.'},
        ]},
    ],
}
