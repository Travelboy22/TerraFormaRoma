// priority: -1000
// Terraforma Roma, by Travelboy22.
// TEMPORARY probe for the intermittent Create crash ("unbound value create:chocolate_bucket").
// Logs, in kubejs/startup.log, when the item and trigger-type registries are filled and whether
// Create's chocolate bucket item exists at that moment. Remove once the crash is understood.
"use strict";

const TR_BuiltIn = Java.loadClass('net.minecraft.core.registries.BuiltInRegistries')
const TR_RL = Java.loadClass('net.minecraft.resources.ResourceLocation')
const TR_bucket = TR_RL.parse('create:chocolate_bucket')
const TR_probe = (where) => {
  console.info(`[TR-REG] ${where}: create:chocolate_bucket registered=${TR_BuiltIn.ITEM.containsKey(TR_bucket)}, `
    + `items=${TR_BuiltIn.ITEM.size()}`)
}

StartupEvents.registry('item', event => TR_probe('item registry event'))
StartupEvents.registry('trigger_type', event => TR_probe('trigger_type registry event'))
StartupEvents.registry('fluid', event => TR_probe('fluid registry event'))
