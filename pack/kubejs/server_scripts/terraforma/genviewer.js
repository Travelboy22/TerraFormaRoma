// TerraFormaRoma, by Travelboy22.
// TFC GenViewer (the J world viewer) refuses everyone on a dedicated server until an operator runs
// `/tfcgenviewer disable_permissions`. In this pack everyone may see the world's biomes, rock and climate maps, so
// the first time a world starts the pack runs that command itself. It runs only once per world (a flag in the
// server's persistent data), so a server admin who turns the permission system back on keeps that choice.
"use strict";

function openGenViewerToAll(event) {
  const server = event.server
  if (server.persistentData.getBoolean('terraforma_genviewer_open')) return
  server.runCommandSilent('tfcgenviewer disable_permissions')
  server.persistentData.putBoolean('terraforma_genviewer_open', true)
  console.info('TerraFormaRoma: TFC GenViewer permissions disabled for this world (everyone may use the viewer)')
}
