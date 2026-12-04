// priority: 0
// TerraFormaRoma, by Travelboy22.
// Tom's Simple Storage is the capstone ("Horreum"). Its base recipes come from Toms_Simple_Storage_in_TFC;
// here the core block is gated behind the Imperial Charter.
"use strict";

function registerTomsStorageRecipes(event) {
  // The Imperial Charter: proof that the province works. Goods from every system of the pack.
  // Wine: any filled wine bottle (olivine, hematitic or volcanic) that really contains wine.
  // Cheese: any Firmalife cheese that is not rotten.
  event.custom({
    type: 'minecraft:crafting_shapeless',
    category: 'misc',
    ingredients: [
      { type: 'tfc:and', children: [
        { tag: 'firmalife:foods/filled_wine_bottles' },
        { type: 'tfc:fluid_content', fluid: { amount: 1, tag: 'firmalife:wine' } }
      ] },
      { type: 'tfc:and', children: [
        { tag: 'firmalife:foods/cheeses' },
        { type: 'tfc:not_rotten' }
      ] },
      { tag: 'c:ingots/black_steel' },   // the Vapor age
      { tag: 'create:packages' },        // goods delivered through the logistics network
      { item: 'minecraft:paper' },
      { item: 'minecraft:paper' }
    ],
    result: { id: 'terraforma:imperial_charter', count: 1 }
  }).id('terraforma:imperial_charter')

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
