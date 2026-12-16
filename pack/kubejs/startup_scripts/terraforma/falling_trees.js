// TerraFormaRoma, by Travelboy22.
// Panda's Falling Trees animates a felled tree toppling over. TFC 4.2 fells trees itself (AxeLoggingHelper): when a
// natural log is broken with an axe it cancels the break and destroys every log at once, so Falling Trees never sees
// the break and the tree just vanishes. Cancelling TFC's LoggingEvent leaves the felling to Falling Trees, which drops
// the same logs, damages the axe per log and plays the fall.
NativeEvents.onEvent('net.dries007.tfc.util.events.LoggingEvent', event => {
  event.setCanceled(true)
})

// Falling Trees 0.14.0 + PandaLib 0.6.2 bug: config/fallingtrees/common.json is read, but PandaLib writes the loaded
// values into new objects behind Falling Trees' `static final` config fields, and Falling Trees keeps reading its
// defaults (measured 2026-12-06: the live config said disable=false, mult=0.5 although the file said otherwise).
// So the pack's settings are set here, on the live objects Falling Trees actually reads, at startup and again when a
// server starts and when the client joins (client and server both compute chopping speed).
//  - chopping slowdown per tree: 1 + 0.125 per log above the first, at most 16 logs, so a big tree takes at most 3x
//    one log (the default 0.5 made it 9x; the user asked for a third of that)
//  - only axes fell a tree; trees up to 512 logs and leaves 25 blocks out (TFC's large trees), as TerraFirmaGreg does
//  - Beneath's crimson and warped trees and all ArborFirmaCraft trees fall too
const TR_FT_BENEATH_LOGS = ['beneath:wood/log/crimson', 'beneath:wood/stripped_log/crimson', 'beneath:wood/wood/crimson',
  'beneath:wood/stripped_wood/crimson', 'beneath:wood/log/warped', 'beneath:wood/stripped_log/warped',
  'beneath:wood/wood/warped', 'beneath:wood/stripped_wood/warped']
const TR_FT_BENEATH_LEAVES = ['beneath:wood/leaves/crimson', 'beneath:wood/leaves/warped']
// ArborFirmaCraft's woods are not in #minecraft:logs / #minecraft:leaves (only TFC's are), so Falling Trees ignored
// them and, with TFC's own felling cancelled above, an AFC tree lost only the chopped log (found 2026-12-10 on an
// araucaria). Listed here from the AFC 2.1.3 jar: every log, wood, stripped log/wood and leaves block.
const TR_FT_AFC_LOGS = [
  'afc:wood/log/ancient_acacia', 'afc:wood/log/ancient_araucaria', 'afc:wood/log/ancient_ash',
  'afc:wood/log/ancient_aspen', 'afc:wood/log/ancient_baobab', 'afc:wood/log/ancient_beech',
  'afc:wood/log/ancient_birch', 'afc:wood/log/ancient_black_oak', 'afc:wood/log/ancient_blackwood',
  'afc:wood/log/ancient_chestnut', 'afc:wood/log/ancient_cypress', 'afc:wood/log/ancient_douglas_fir',
  'afc:wood/log/ancient_eucalyptus', 'afc:wood/log/ancient_fig', 'afc:wood/log/ancient_ginkgo',
  'afc:wood/log/ancient_gum_arabic', 'afc:wood/log/ancient_hevea', 'afc:wood/log/ancient_hickory',
  'afc:wood/log/ancient_ipe', 'afc:wood/log/ancient_ironwood', 'afc:wood/log/ancient_kapok',
  'afc:wood/log/ancient_kauri', 'afc:wood/log/ancient_mahoe', 'afc:wood/log/ancient_mahogany',
  'afc:wood/log/ancient_mangrove', 'afc:wood/log/ancient_maple', 'afc:wood/log/ancient_oak',
  'afc:wood/log/ancient_palm', 'afc:wood/log/ancient_pine', 'afc:wood/log/ancient_poplar',
  'afc:wood/log/ancient_rainbow_eucalyptus', 'afc:wood/log/ancient_redcedar', 'afc:wood/log/ancient_rosewood',
  'afc:wood/log/ancient_rubber_fig', 'afc:wood/log/ancient_sequoia', 'afc:wood/log/ancient_spruce',
  'afc:wood/log/ancient_sycamore', 'afc:wood/log/ancient_teak', 'afc:wood/log/ancient_tualang',
  'afc:wood/log/ancient_white_cedar', 'afc:wood/log/ancient_willow', 'afc:wood/log/araucaria', 'afc:wood/log/baobab',
  'afc:wood/log/beech', 'afc:wood/log/black_oak', 'afc:wood/log/cypress', 'afc:wood/log/eucalyptus',
  'afc:wood/log/fig', 'afc:wood/log/ginkgo', 'afc:wood/log/gum_arabic', 'afc:wood/log/hevea', 'afc:wood/log/ipe',
  'afc:wood/log/ironwood', 'afc:wood/log/kauri', 'afc:wood/log/mahoe', 'afc:wood/log/mahogany',
  'afc:wood/log/poplar', 'afc:wood/log/rainbow_eucalyptus', 'afc:wood/log/redcedar', 'afc:wood/log/rubber_fig',
  'afc:wood/log/teak', 'afc:wood/log/tualang', 'afc:wood/stripped_log/araucaria', 'afc:wood/stripped_log/baobab',
  'afc:wood/stripped_log/beech', 'afc:wood/stripped_log/cypress', 'afc:wood/stripped_log/eucalyptus',
  'afc:wood/stripped_log/fig', 'afc:wood/stripped_log/ginkgo', 'afc:wood/stripped_log/hevea',
  'afc:wood/stripped_log/ipe', 'afc:wood/stripped_log/ironwood', 'afc:wood/stripped_log/mahoe',
  'afc:wood/stripped_log/mahogany', 'afc:wood/stripped_log/teak', 'afc:wood/stripped_log/tualang',
  'afc:wood/stripped_wood/araucaria', 'afc:wood/stripped_wood/baobab', 'afc:wood/stripped_wood/beech',
  'afc:wood/stripped_wood/cypress', 'afc:wood/stripped_wood/eucalyptus', 'afc:wood/stripped_wood/fig',
  'afc:wood/stripped_wood/ginkgo', 'afc:wood/stripped_wood/hevea', 'afc:wood/stripped_wood/ipe',
  'afc:wood/stripped_wood/ironwood', 'afc:wood/stripped_wood/mahoe', 'afc:wood/stripped_wood/mahogany',
  'afc:wood/stripped_wood/teak', 'afc:wood/stripped_wood/tualang', 'afc:wood/wood/ancient_acacia',
  'afc:wood/wood/ancient_araucaria', 'afc:wood/wood/ancient_ash', 'afc:wood/wood/ancient_aspen',
  'afc:wood/wood/ancient_baobab', 'afc:wood/wood/ancient_beech', 'afc:wood/wood/ancient_birch',
  'afc:wood/wood/ancient_black_oak', 'afc:wood/wood/ancient_blackwood', 'afc:wood/wood/ancient_chestnut',
  'afc:wood/wood/ancient_cypress', 'afc:wood/wood/ancient_douglas_fir', 'afc:wood/wood/ancient_eucalyptus',
  'afc:wood/wood/ancient_fig', 'afc:wood/wood/ancient_ginkgo', 'afc:wood/wood/ancient_gum_arabic',
  'afc:wood/wood/ancient_hevea', 'afc:wood/wood/ancient_hickory', 'afc:wood/wood/ancient_ipe',
  'afc:wood/wood/ancient_ironwood', 'afc:wood/wood/ancient_kapok', 'afc:wood/wood/ancient_kauri',
  'afc:wood/wood/ancient_mahoe', 'afc:wood/wood/ancient_mahogany', 'afc:wood/wood/ancient_mangrove',
  'afc:wood/wood/ancient_maple', 'afc:wood/wood/ancient_oak', 'afc:wood/wood/ancient_palm',
  'afc:wood/wood/ancient_pine', 'afc:wood/wood/ancient_poplar', 'afc:wood/wood/ancient_rainbow_eucalyptus',
  'afc:wood/wood/ancient_redcedar', 'afc:wood/wood/ancient_rosewood', 'afc:wood/wood/ancient_rubber_fig',
  'afc:wood/wood/ancient_sequoia', 'afc:wood/wood/ancient_spruce', 'afc:wood/wood/ancient_sycamore',
  'afc:wood/wood/ancient_teak', 'afc:wood/wood/ancient_tualang', 'afc:wood/wood/ancient_white_cedar',
  'afc:wood/wood/ancient_willow', 'afc:wood/wood/araucaria', 'afc:wood/wood/baobab', 'afc:wood/wood/beech',
  'afc:wood/wood/black_oak', 'afc:wood/wood/cypress', 'afc:wood/wood/eucalyptus', 'afc:wood/wood/fig',
  'afc:wood/wood/ginkgo', 'afc:wood/wood/gum_arabic', 'afc:wood/wood/hevea', 'afc:wood/wood/ipe',
  'afc:wood/wood/ironwood', 'afc:wood/wood/kauri', 'afc:wood/wood/mahoe', 'afc:wood/wood/mahogany',
  'afc:wood/wood/poplar', 'afc:wood/wood/rainbow_eucalyptus', 'afc:wood/wood/redcedar', 'afc:wood/wood/rubber_fig',
  'afc:wood/wood/teak', 'afc:wood/wood/tualang'
]
const TR_FT_AFC_LEAVES = [
  'afc:wood/leaves/acacia_koa', 'afc:wood/leaves/araucaria', 'afc:wood/leaves/atlas_cedar',
  'afc:wood/leaves/bald_cypress', 'afc:wood/leaves/balsam_fir', 'afc:wood/leaves/baobab', 'afc:wood/leaves/beech',
  'afc:wood/leaves/bigleaf_maple', 'afc:wood/leaves/black_beech', 'afc:wood/leaves/black_oak',
  'afc:wood/leaves/black_spruce', 'afc:wood/leaves/chinquapin', 'afc:wood/leaves/coast_redwood',
  'afc:wood/leaves/coast_spruce', 'afc:wood/leaves/columnar_araucaria', 'afc:wood/leaves/cypress',
  'afc:wood/leaves/dawn_redwood', 'afc:wood/leaves/eucalyptus', 'afc:wood/leaves/fig',
  'afc:wood/leaves/flame_of_the_forest', 'afc:wood/leaves/giant_rosewood', 'afc:wood/leaves/ginkgo',
  'afc:wood/leaves/gum_arabic', 'afc:wood/leaves/hardy_chestnut', 'afc:wood/leaves/hevea',
  'afc:wood/leaves/horsetail_ironwood', 'afc:wood/leaves/huangshan_pine', 'afc:wood/leaves/ipe',
  'afc:wood/leaves/iroko_teak', 'afc:wood/leaves/ironwood', 'afc:wood/leaves/jaggery_palm',
  'afc:wood/leaves/juniper', 'afc:wood/leaves/kauri', 'afc:wood/leaves/lebombo_ironwood', 'afc:wood/leaves/live_oak',
  'afc:wood/leaves/mahoe', 'afc:wood/leaves/mahogany', 'afc:wood/leaves/mountain_ash',
  'afc:wood/leaves/mountain_fir', 'afc:wood/leaves/mpingo_blackwood', 'afc:wood/leaves/parana',
  'afc:wood/leaves/poplar', 'afc:wood/leaves/rainbow_eucalyptus', 'afc:wood/leaves/rauli_beech',
  'afc:wood/leaves/red_pine', 'afc:wood/leaves/red_silk_cotton', 'afc:wood/leaves/redcedar',
  'afc:wood/leaves/rubber_fig', 'afc:wood/leaves/sapele_mahogany', 'afc:wood/leaves/scrub_hickory',
  'afc:wood/leaves/sitka_spruce', 'afc:wood/leaves/small_leaf_mahogany', 'afc:wood/leaves/stone_pine',
  'afc:wood/leaves/tamarack', 'afc:wood/leaves/teak', 'afc:wood/leaves/tualang', 'afc:wood/leaves/weeping_cypress',
  'afc:wood/leaves/weeping_maple', 'afc:wood/leaves/weeping_willow'
]

// Dynamic Trees (DT TFC, Arbor Dynamica) fells its own trees and drops their logs. Its branch blocks are in
// #minecraft:logs, so Falling Trees grabbed the same tree too and neither dropped any wood (found 2026-12-16 on a
// grown baobab: both a DT falling tree and a Falling Trees tree entity spawned, no logs). Every DT branch, root and
// trunk shell block is blacklisted, read from the block registry so new DT trees are covered.
function TR_dynamicTreeBlocks() {
  let ids = []
  let blocks = Java.loadClass('net.minecraft.core.registries.BuiltInRegistries').BLOCK
  blocks.keySet().forEach(rl => {
    let id = String(rl)
    if (/^(dynamictrees|dttfc|arbordynamica):/.test(id) && /(_branch|_root|trunk_shell)$/.test(id)) ids.push(id)
  })
  return ids
}

function TR_applyFallingTreesSettings(where) {
  try {
    let ftCfg = Java.loadClass('dev.pandasystems.fallingtrees.config.CommonConfig').INSTANCE
    let ftSpeed = ftCfg.getDynamicMiningSpeed()
    ftSpeed.setDisable(false)
    ftSpeed.setSpeedMultiplication(0.125)
    ftSpeed.setMaxSpeedMultiplication(16.0)
    let ftGeneric = ftCfg.getTrees().getGenericTree()
    ftGeneric.setRequireTool(true)
    ftGeneric.getAlgorithm().setMaxLeavesRadius(25)
    ftGeneric.getAlgorithm().setMaxLogAmount(512)
    ftGeneric.getLogFilter().setWhitelist(TR_FT_BENEATH_LOGS.concat(TR_FT_AFC_LOGS))
    let dtBlocks = TR_dynamicTreeBlocks()
    ftGeneric.getLogFilter().setBlacklist(dtBlocks)
    ftGeneric.getLeavesFilter().setWhitelist(TR_FT_BENEATH_LEAVES.concat(TR_FT_AFC_LEAVES))
    console.info('[TR-FT] Falling Trees settings applied (' + where + '): disable=' + ftSpeed.getDisable()
      + ' mult=' + ftSpeed.getSpeedMultiplication() + ' max=' + ftSpeed.getMaxSpeedMultiplication()
      + ' requireTool=' + ftGeneric.getRequireTool() + ' maxLogs=' + ftGeneric.getAlgorithm().getMaxLogAmount()
      + ' dtBlacklist=' + dtBlocks.length)
  } catch (err) {
    console.error('[TR-FT] could not apply Falling Trees settings (' + where + '): ' + err)
  }
}

// A falling tree is one entity whose box is only its base block, and Falling Trees doesn't widen it for drawing, so
// the game stopped drawing the whole tree as soon as the base left the screen (looking up at the crown as it fell,
// reported 2026-12-09). noCulling makes the game draw it whenever it is in range.
NativeEvents.onEvent('net.neoforged.neoforge.event.entity.EntityJoinLevelEvent', event => {
  try {
    let ftJoined = event.getEntity()
    if (ftJoined && String(ftJoined.getType()).startsWith('fallingtrees:')) {   // EntityType prints as its id
      ftJoined.noCulling = true
    }
  } catch (err) {
    console.error('[TR-FT] could not turn off culling for a falling tree: ' + err)
  }
})

TR_applyFallingTreesSettings('startup')
NativeEvents.onEvent('net.neoforged.neoforge.event.server.ServerStartedEvent', event => TR_applyFallingTreesSettings('server started'))
NativeEvents.onEvent('net.neoforged.neoforge.client.event.ClientPlayerNetworkEvent$LoggingIn', event => TR_applyFallingTreesSettings('client joined'))
