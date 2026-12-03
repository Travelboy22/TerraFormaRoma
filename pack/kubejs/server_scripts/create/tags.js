// priority: 0
// Terraforma Roma, by Travelboy22.
// Metal map: Create asks for c:plates/*, c:ingots/iron etc.; TFC makes sheets on the anvil.
// These tags let TFC metal stand in everywhere Create (and its add-ons) expect plates/ingots.
"use strict";

function registerCreateItemTags(event) {
  // Every TFC sheet counts as the matching Create "plate".
  const sheetMetals = ['copper', 'brass', 'gold', 'zinc', 'tin', 'bronze', 'bismuth_bronze', 'black_bronze',
    'wrought_iron', 'cast_iron', 'steel', 'black_steel', 'red_steel', 'blue_steel', 'silver', 'nickel']
  sheetMetals.forEach(m => event.add(`c:plates/${m}`, `tfc:metal/sheet/${m}`))

  // "Iron" in Create means TFC wrought iron.
  event.add('c:plates/iron', 'tfc:metal/sheet/wrought_iron')
  event.add('c:ingots/iron', 'tfc:metal/ingot/wrought_iron')
  event.add('c:storage_blocks/iron', 'tfc:metal/block/wrought_iron')

  // Obsidian plates (railway casing, schedules) become black steel: black steel gates the railways.
  event.add('c:plates/obsidian', 'tfc:metal/sheet/black_steel')

  // Steam Powered's bronze parts accept every TFC bronze.
  event.add('steampowered:bronzeplate', ['tfc:metal/sheet/bronze', 'tfc:metal/sheet/bismuth_bronze', 'tfc:metal/sheet/black_bronze'])
  event.add('steampowered:bronze', ['tfc:metal/ingot/bronze', 'tfc:metal/ingot/bismuth_bronze', 'tfc:metal/ingot/black_bronze'])
}
