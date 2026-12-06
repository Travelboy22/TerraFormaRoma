// TerraFormaRoma, by Travelboy22.
// TFC Astikor Carts registers carts, plows, reapers, seed drills and wheels for every ArborFirmaCraft wood (and
// crimson/warped), but ships no recipes, textures or item models for them: they can't be made and show as
// missing-texture items. Hide them from the recipe viewer.
// Also hidden: Textile beta's gloves and apron (no textures or recipes yet) and Via Romana's internal warp block.
const TFR_UNMADE_CART_WOODS = /^tfcastikorcarts:[a-z_]+\/(acacia_koa|atlas_cedar|bald_cypress|balsam_fir|bigleaf_maple|black_beech|black_oak|black_spruce|chinquapin|coast_redwood|coast_spruce|columnar_araucaria|crimson|dawn_redwood|flame_of_the_forest|giant_rosewood|gum_arabic|hardy_chestnut|horsetail_ironwood|huangshan_pine|iroko_teak|jaggery_palm|juniper|kauri|lebombo_ironwood|live_oak|mountain_ash|mountain_fir|mpingo_blackwood|parana|poplar|rainbow_eucalyptus|rauli_beech|red_pine|red_silk_cotton|redcedar|rubber_fig|sapele_mahogany|scrub_hickory|sitka_spruce|small_leaf_mahogany|stone_pine|tamarack|warped|weeping_cypress|weeping_maple|weeping_willow)$/

RecipeViewerEvents.removeEntries('item', event => {
  event.remove(TFR_UNMADE_CART_WOODS)
  event.remove(/^textile:(cotton|leather|silk|wool)_gloves$/)
  event.remove('textile:leather_apron')
  event.remove('via_romana:warp_block')
  // Nothing in a TFC world provides these: Farmer's Delight's own cabbage and onion never generate (TFC's
  // cabbage and onion stand in), Beneath's ghost pepper has no source, and Caupona's walnut, wolfberry and fig
  // trees and its silphium only spawn in vanilla biomes a TFC world doesn't have.
  event.remove(/^farmersdelight:(cabbage|cabbage_seeds|cabbage_crate|onion|onion_crate)$/)
  event.remove(/^beneath:(seeds\/)?ghost_pepper$/)
  event.remove(/^caupona:(walnut|wolfberr|fig_|silphium)/)
  // Firma: Civilization port: icon-only items (pictures for the field guide), and aleki's Nifty Ships' own cannon
  // and scaffolding, which the port replaces with its own (the port's cannon, firmacivport:watercraft_frame_*).
  event.remove(/^(firmacivport|alekiships):.*icon_only$/)
  event.remove(/^alekiships:(cannon|watercraft_frame_angled|watercraft_frame_flat)$/)
})
