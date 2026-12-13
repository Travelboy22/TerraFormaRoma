// priority: 0
// TerraFormaRoma, by Travelboy22.
// Create machines doing TFC processing at scale (Ingenium age). Only for inputs that don't rot:
// Create can't check "not rotten" or carry the food date, so food stays on TFC's own tools.
"use strict";

function registerCreateProcessingRecipes(event) {
  // Olive press line: 5 olive paste + 1000 mB water in a heated basin -> olive oil water
  // (TFC: the same in a pot over a fire). The barrel step to olive oil stays TFC's.
  const paste = { item: 'tfc:olive_paste' }
  event.custom({
    type: 'create:mixing',
    heat_requirement: 'heated',
    ingredients: [paste, paste, paste, paste, paste,
      { type: 'neoforge:single', amount: 1000, fluid: 'minecraft:water' }],
    results: [{ id: 'tfc:olive_oil_water', amount: 1000 }]
  }).id('terraforma:create/mixing/olive_oil_water')

  // Brass in a heated mixer, at TFC's ratio (90 % copper, 10 % zinc), giving TFC brass.
  event.remove({ id: 'create:mixing/brass_ingot' })
  const cu = { tag: 'c:ingots/copper' }
  event.custom({
    type: 'create:mixing',
    heat_requirement: 'heated',
    ingredients: [cu, cu, cu, cu, cu, cu, cu, cu, cu, { tag: 'c:ingots/zinc' }],
    results: [{ id: 'tfc:metal/ingot/brass', count: 10 }]
  }).id('terraforma:create/mixing/brass')

  // Sawmill: a mechanical saw cuts any TFC or ArborFirmaCraft log into 8 lumber, the same as a hand saw.
  ;['acacia', 'ash', 'aspen', 'birch', 'blackwood', 'chestnut', 'douglas_fir', 'hickory', 'kapok', 'mangrove', 'maple', 'oak', 'palm', 'pine', 'rosewood', 'sequoia', 'spruce', 'sycamore', 'white_cedar', 'willow'].forEach(w => event.custom({
    type: 'create:cutting', ingredients: [{ tag: `tfc:${w}_logs` }], processing_time: 50,
    results: [{ id: `tfc:wood/lumber/${w}`, count: 8 }]
  }).id(`terraforma:create/cutting/lumber/${w}`))
  ;['araucaria', 'baobab', 'beech', 'cypress', 'eucalyptus', 'fig', 'ginkgo', 'hevea', 'ipe', 'ironwood', 'mahoe', 'mahogany', 'teak', 'tualang'].forEach(w => event.custom({
    type: 'create:cutting', ingredients: [{ tag: `afc:${w}_logs` }], processing_time: 50,
    results: [{ id: `afc:wood/lumber/${w}`, count: 8 }]
  }).id(`terraforma:create/cutting/lumber/afc_${w}`))
}
