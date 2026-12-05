# TerraFormaRoma, by Travelboy22. Ferrum quests for Create: Aquaeductus: the bucket chain and the aqueduct well.
EXTEND = {'chapter': 'ferrum', 'quests': [
    {'key': 'aq_bucket_chain', 'x': 12, 'y': 11, 'deps': ['wrought_iron', 'aes.aq_screw'],
     'optional': True, 'shape': 'heart', 'title': 'The Bucket Chain',
     'desc': ['A wrought iron chain of buckets lifts water straight up, up to sixteen blocks: higher than any '
              'screw, and the slowest. The machine that drained Roman mines.'],
     'tasks': [{'item': 'createaquaeductus:bucket_chain'}]},
    {'key': 'aq_well', 'x': 14, 'y': 11, 'deps': ['aq_bucket_chain'], 'optional': True, 'shape': 'heart',
     'title': 'Lifting in Stages',
     'desc': ['Lead an aqueduct line into an Aqueduct Well and build a bucket chain down into it: it scoops up '
              'the line\'s water and lifts it into a higher aqueduct. Each stage needs its own power.'],
     'tasks': [{'item': 'createaquaeductus:aqueduct_well'}]},
]}
