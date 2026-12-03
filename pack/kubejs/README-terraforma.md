# Terraforma Roma KubeJS scripts

By Travelboy22. Layout inspired by TerraFirmaGreg-Modern (LGPL-3.0); all scripts written fresh for KubeJS 7.

- startup_scripts/main.js        registers items/blocks; calls terraforma/*.js helpers
- startup_scripts/terraforma/    constants shared by all scripts (global.TR)
- server_scripts/main.js         the only file that registers server events; calls register<Mod>Recipes(event) etc.
- server_scripts/<mod>/          one folder per mod: recipes.js, tags.js, data.js (function definitions only)
- data/                          datapack overrides (e.g. disabled broken optional-compat recipes)
