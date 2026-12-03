// priority: 0
// Terraforma Roma, by Travelboy22.
// Brass and steam tier of Create:
//   - no blazes in TFC worlds: the blaze burner is built directly as the "Fornax" (fire bricks, grate, charcoal)
//   - TFC workbenches stand in for the crafting table in Create recipes
//   - the mechanical pump (aqueducts) needs steel
//   - Create milling/crushing of TFC ores and minerals: generated datapack recipes in kubejs/data/terraforma/recipe
"use strict";

function registerCreateSteamRecipes(event) {
  // --- Fornax (renamed blaze burner). ------------------------------------------------------------
  event.remove({ id: 'create:crafting/kinetics/empty_blaze_burner' })
  event.shaped('create:blaze_burner', ['IGI', 'FCF', 'FFF'], {
    I: '#c:sheets/wrought_iron',
    G: 'tfc:metal/grate/wrought_iron',
    C: 'minecraft:charcoal',
    F: 'tfc:fire_bricks'
  }).id('terraforma:create/fornax')

  // --- TFC workbenches instead of the vanilla crafting table. ------------------------------------
  event.replaceInput({ mod: 'create' }, 'minecraft:crafting_table', '#c:player_workstations/crafting_tables')

  // --- Mechanical pump: steel (Ingenium age). ----------------------------------------------------
  event.remove({ id: 'create:crafting/kinetics/mechanical_pump' })
  event.shapeless('create:mechanical_pump', ['create:cogwheel', 'create:fluid_pipe', '#c:plates/steel'])
    .id('terraforma:create/mechanical_pump')

  // --- Steam Powered: every engine is built around a Create steam engine (black steel, Vapor age). --
  // Same shape as the mod's own recipes; the piston is replaced by the steam engine.
  const engines = { bronze: ['#steampowered:bronzeplate', '#steampowered:bronze'],
                    cast_iron: ['#c:plates/iron', '#c:ingots/iron'],
                    steel: ['#c:plates/steel', '#c:ingots/steel'] }
  Object.keys(engines).forEach(metal => {
    const [plate, ingot] = engines[metal]
    event.remove({ id: `steampowered:${metal}_steam_engine` })
    event.custom({
      type: 'create:mechanical_crafting',
      accept_mirrored: true,
      pattern: ['PCB', 'PCI', 'PCB'],
      key: {
        P: { tag: plate.substring(1) },
        B: { tag: ingot.substring(1) },
        C: { item: 'create:fluid_pipe' },
        I: { item: 'create:steam_engine' }
      },
      result: { id: `steampowered:${metal}_steam_engine` }
    }).id(`terraforma:steampowered/${metal}_steam_engine`)
  })
  // No electricity in Terraforma Roma.
  event.remove({ id: 'steampowered:alternator' })
}

function registerCreateSteamBlockTags(event) {
  // A lit TFC firepit, charcoal forge or bloomery under a boiler counts as a passive heater.
  event.add('create:passive_boiler_heaters', ['tfc:firepit', 'tfc:charcoal_forge', 'tfc:grill'])
}

function registerCreateSteamItemTags(event) {
  // TFC barrels for Create's fluid tank and item vault recipes.
  event.add('c:barrels/wooden', '#tfc:barrels')
  // Track sleepers: TFC smooth stone slabs (vanilla stone slabs don't exist in TFC worlds).
  event.add('create:sleepers', '#c:stones/smooth_slabs')
  // Sand paper: TFC white and yellow sand.
  event.add('c:sands/colorless', ['tfc:sand/white', 'tfc:sand/yellow'])
}
