// priority: 0
// Terraforma Roma, by Travelboy22.
// Tom's Simple Storage is the capstone ("Horreum"). Its base recipes come from Toms_Simple_Storage_in_TFC;
// here the core block is gated behind the Imperial Charter.
"use strict";

function registerTomsStorageRecipes(event) {
  // The Imperial Charter: proof that the province works. Goods from every system of the pack.
  // TODO(phase 3): require preserved (brined/smoked) meat via a KubeJS TFC trait ingredient once that API is checked.
  event.shapeless('terraforma:imperial_charter', [
    'firmalife:olivine_wine_bottle',   // wine
    'firmalife:food/gouda',            // aged cheese
    'tfc:metal/ingot/black_steel',     // the Vapor age
    '#create:packages',                // goods delivered through the logistics network
    'minecraft:paper',
    'minecraft:paper'
  ]).id('terraforma:imperial_charter')

  // The Inventory Connector is the heart of a Horreum: it needs the Charter.
  event.remove({ output: 'toms_storage:inventory_connector' })
  event.shaped('toms_storage:inventory_connector', [
    'PMP',
    'cXc',
    'PMP'
  ], {
    P: '#minecraft:planks',
    M: 'tfc:brass_mechanisms',
    c: '#c:chests',
    X: 'terraforma:imperial_charter'
  }).id('terraforma:toms_storage/inventory_connector')
}
