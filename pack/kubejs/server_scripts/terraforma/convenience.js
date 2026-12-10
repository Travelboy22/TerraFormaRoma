// TerraFormaRoma, by Travelboy22.
// Small convenience recipes the user asked for.
ServerEvents.recipes(event => {
  // Firmalife drying mat from kelp: three of TFC's leafy or winged kelp across the middle row, next to Firmalife's own
  // recipe (three fruit leaves). TerraFirmaGreg Modern does the same.
  event.shaped('firmalife:drying_mat', ['   ', 'KKK', '   '], { K: 'tfc:plant/leafy_kelp' })
    .id('terraforma:drying_mat_from_leafy_kelp')
  event.shaped('firmalife:drying_mat', ['   ', 'KKK', '   '], { K: 'tfc:plant/winged_kelp' })
    .id('terraforma:drying_mat_from_winged_kelp')
})
