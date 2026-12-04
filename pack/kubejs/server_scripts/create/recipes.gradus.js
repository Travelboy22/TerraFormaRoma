// TerraFormaRoma, by Travelboy22. Create: Gradus (tiered kinetic parts): TFC-style recipes.
// Shafts come from anvil-made rods and large cogwheels from sheets, at the same metal cost as the mod's
// defaults (half an ingot per shaft, two ingots per large cogwheel). Cogwheels (shaft + ingot), gearboxes and
// conversions keep the mod's own recipes, which already take TFC ingots through creategradus:ingredients/<tier>.
// The replacements keep the mod's recipe ids, so the Wright's Gradus book shows them.
ServerEvents.recipes(event => {
  ;['bronze', 'wrought_iron', 'steel', 'black_steel'].forEach(tier => {
    event.remove({ id: `creategradus:${tier}_shaft` })
    event.shaped(`2x creategradus:${tier}_shaft`, ['R', 'R'], { R: `#c:rods/${tier}` })
      .id(`creategradus:${tier}_shaft`)
    event.remove({ id: `creategradus:${tier}_large_cogwheel` })
    event.shapeless(`creategradus:${tier}_large_cogwheel`, [`creategradus:${tier}_shaft`, `#c:sheets/${tier}`])
      .id(`creategradus:${tier}_large_cogwheel`)
  })
})
