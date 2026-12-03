// priority: 0
// Terraforma Roma, by Travelboy22.
// Create, rebuilt on TFC materials and gated by the anvil ages:
//   Aes (bronze):        andesite alloy, shafts, cogwheels, hand crank, horse crank, millstone
//   Ferrum (wrought iron): water wheel, basin, press, andesite casing machines
//   Vapor (black steel):  steam engine, railway casing (trains, stations, controls)
"use strict";

function registerCreateRecipes(event) {
  // --- Andesite alloy: TFC andesite + tin, worked with flux. --------------------------------------
  event.remove({ output: 'create:andesite_alloy', type: 'minecraft:crafting_shaped' })
  event.remove({ id: 'create:crafting/materials/andesite_alloy_from_zinc' })
  event.remove({ id: 'create:mixing/andesite_alloy' })
  event.remove({ id: 'create:mixing/andesite_alloy_from_zinc' })
  event.shapeless('4x create:andesite_alloy', [
    'tfc:rock/loose/andesite', 'tfc:rock/loose/andesite', 'tfc:rock/loose/andesite', 'tfc:rock/loose/andesite',
    '#c:ingots/tin', 'tfc:powder/flux'
  ]).id('terraforma:create/andesite_alloy')
  // Mechanised: the mixer gets a better yield and skips the flux.
  event.custom({
    type: 'create:mixing',
    ingredients: [
      { item: 'tfc:rock/loose/andesite' }, { item: 'tfc:rock/loose/andesite' },
      { item: 'tfc:rock/loose/andesite' }, { item: 'tfc:rock/loose/andesite' },
      { tag: 'c:ingots/tin' }
    ],
    results: [{ id: 'create:andesite_alloy', count: 6 }]
  }).id('terraforma:create/mixing/andesite_alloy')

  // --- Shafts are pricier than vanilla Create (8 -> 4). ------------------------------------------
  event.remove({ id: 'create:crafting/kinetics/shaft' })
  event.shaped('4x create:shaft', ['A', 'A'], { A: 'create:andesite_alloy' }).id('terraforma:create/shaft')

  // --- Horse crank (Create Horse Power ships a 1.20-format recipe that 1.21 ignores). -------------
  event.shaped('createhorsepower:horse_crank', [' F ', ' C ', 'SSS'], {
    F: '#minecraft:wooden_fences',
    C: 'create:cogwheel',
    S: '#c:stones/raw'
  }).id('terraforma:createhorsepower/horse_crank')

  // --- Millstone: built around a TFC quern. -------------------------------------------------------
  event.remove({ id: 'create:crafting/kinetics/millstone' })
  event.shaped('create:millstone', ['C', 'S', 'Q'], {
    C: 'create:cogwheel', S: 'create:andesite_casing', Q: 'tfc:quern'
  }).id('terraforma:create/millstone')

  // --- Ferrum: water wheel, basin and press need wrought iron. -----------------------------------
  event.remove({ id: 'create:crafting/kinetics/water_wheel' })
  event.shaped('create:water_wheel', ['LRL', 'RCR', 'LRL'], {
    L: '#tfc:lumber', R: '#c:rods/wrought_iron', C: 'create:shaft'
  }).id('terraforma:create/water_wheel')

  event.remove({ id: 'create:crafting/kinetics/basin' })
  event.shaped('create:basin', ['A A', 'ASA'], {
    A: 'create:andesite_alloy', S: '#c:sheets/wrought_iron'
  }).id('terraforma:create/basin')

  event.remove({ id: 'create:crafting/kinetics/mechanical_press' })
  event.shaped('create:mechanical_press', ['S', 'C', 'D'], {
    S: 'create:shaft', C: 'create:andesite_casing', D: '#c:double_ingots/wrought_iron'
  }).id('terraforma:create/mechanical_press')

  // --- Press: TFC double ingots -> TFC sheets (the mechanised anvil). ----------------------------
  ;['create:pressing/iron_ingot', 'create:pressing/gold_ingot', 'create:pressing/copper_ingot', 'create:pressing/brass_ingot']
    .forEach(id => event.remove({ id: id }))
  const pressMetals = ['copper', 'brass', 'gold', 'zinc', 'tin', 'bronze', 'bismuth_bronze', 'black_bronze',
    'wrought_iron', 'steel', 'silver', 'nickel']
  pressMetals.forEach(m => {
    event.custom({
      type: 'create:pressing',
      ingredients: [{ tag: `c:double_ingots/${m}` }],
      results: [{ id: `tfc:metal/sheet/${m}` }]
    }).id(`terraforma:create/pressing/${m}_sheet`)
  })

  // --- Rose quartz from a TFC gem (no nether quartz in TFC worlds). -------------------------------
  event.remove({ id: 'create:crafting/materials/rose_quartz' })
  event.shapeless('create:rose_quartz', [
    ['tfc:gem/opal', 'tfc:gem/amethyst', 'tfc:gem/ruby'],
    'minecraft:redstone', 'minecraft:redstone', 'minecraft:redstone', 'minecraft:redstone'
  ]).id('terraforma:create/rose_quartz')

  // --- Vapor: the Create steam engine and the railways need black steel. --------------------------
  event.remove({ id: 'create:crafting/kinetics/steam_engine' })
  event.shaped('create:steam_engine', ['P', 'A', 'C'], {
    P: '#c:sheets/black_steel', A: 'create:andesite_alloy', C: '#c:storage_blocks/copper'
  }).id('terraforma:create/steam_engine')
  // Railway casing already needs c:plates/obsidian, which tags.js maps to black steel sheets.

  // Schedules: paper and ink, not metal.
  event.remove({ id: 'create:crafting/kinetics/schedule' })
  event.shapeless('2x create:schedule', ['minecraft:paper', 'minecraft:paper', '#c:dyes/black'])
    .id('terraforma:create/schedule')
}
