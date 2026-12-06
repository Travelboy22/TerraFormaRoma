# TerraFormaRoma, by Travelboy22. Firma Fulcra (Travelboy22's mine supports): the wrought iron girder, Ferrum.
FG = 'tfc:field_guide tfc:'
FF = FG + 'firmafulcra/'

EXTEND = {'chapter': 'ferrum', 'quests': [
    {'key': 'fulcra_girder', 'deps': ['wrought_iron', 'aes.supports'], 'shape': 'heart', 'optional': True,
     'title': 'The Iron Girder', 'guide_page': FF + 'wrought_iron_girder',
     'desc': ['A wrought iron double sheet on the anvil gives two girders. Placed on the ground a girder raises '
              'an iron post four high; used on the side of a post it spans to the next post up to nine blocks '
              'away. Holds 2 up, 2 down and 6 around, and iron does not burn.'],
     'tasks': [{'item': 'firmafulcra:wrought_iron_girder', 'count': 6}]},
]}
