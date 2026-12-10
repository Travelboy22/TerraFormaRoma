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
//  - Beneath's crimson and warped trees fall too
const TR_FT_BENEATH_LOGS = ['beneath:wood/log/crimson', 'beneath:wood/stripped_log/crimson', 'beneath:wood/wood/crimson',
  'beneath:wood/stripped_wood/crimson', 'beneath:wood/log/warped', 'beneath:wood/stripped_log/warped',
  'beneath:wood/wood/warped', 'beneath:wood/stripped_wood/warped']
const TR_FT_BENEATH_LEAVES = ['beneath:wood/leaves/crimson', 'beneath:wood/leaves/warped']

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
    ftGeneric.getLogFilter().setWhitelist(TR_FT_BENEATH_LOGS)
    ftGeneric.getLeavesFilter().setWhitelist(TR_FT_BENEATH_LEAVES)
    console.info('[TR-FT] Falling Trees settings applied (' + where + '): disable=' + ftSpeed.getDisable()
      + ' mult=' + ftSpeed.getSpeedMultiplication() + ' max=' + ftSpeed.getMaxSpeedMultiplication()
      + ' requireTool=' + ftGeneric.getRequireTool() + ' maxLogs=' + ftGeneric.getAlgorithm().getMaxLogAmount())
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
