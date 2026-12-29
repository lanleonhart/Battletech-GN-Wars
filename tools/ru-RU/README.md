# Russian localization for GN Wars 0.5.47

The pack already reads the four `Localization.json` tables updated in this change. They cover equipment, ammunition, piloting and related messages. The files under `tools/ru-RU` are maintainer inputs and offline tests. Keep this directory out of player builds.

## How to review

| Area | Source | Use |
|---|---|---|
| Existing CustomLocalization tables | `CustomActivatableEquipment`, `CustomAmmoCategories`, `CustomUnits` | 660 updated records and 20 additions. Ten Russian values in English fields of RU-only tables were moved to the Russian field. The parent tables supply English. |
| Fixed captions and messages | Five TSVs here, [UI guide](ui/README.md) | Generate `RussianUi.cs` for GN Core and CoopMissions. It has 1,177 exact keys. |
| Display fields across 24 modules | 18 JSON catalogs in [content](content/) | Generate `RussianContent.cs` with 7,213 scoped translations. Another 121 records retain names, measurements or technical identifiers. |
| Regression data | `content/token_ui_ru.json` and `content/ammo_components_ru.json` | Compare the four pack tables against the reviewed entries. Some English phrases map to multiple keys. |

The two helpers require call sites in the respective source projects. This repository distributes those mods as compiled assemblies. Merging this change alone will only affect strings that the existing mods already read from the four tables. No binaries are included. The [war client changes](https://github.com/lanleonhart/PersistentMapClient/pull/1) are independent.

## Generate and check

From this directory, use Python 3.11 with its standard library. The following commands do not need a game install.

~~~powershell
python -B ./content/check_tables.py
python -B ./content/check_terminology.py
python -B ./content/test_checks.py
python -B ./ui/generate.py
python -B ./content/generate_content.py
~~~

For a smaller build, generate only the modules the project displays.

~~~powershell
python -B ./content/generate_content.py --mod "GN Core" --mod "InnerSphereMap" --output "$env:TEMP/MapContent.cs"
~~~

With a clean GN Wars 0.5.47 installation, use the following additional checks. Set `$Game` to the BATTLETECH directory containing `Mods` and `BattleTech_Data`. The two PowerShell tests require the Windows .NET Framework compiler and the game's own assemblies. Run them after generating both complete helpers.

~~~powershell
foreach ($name in 'career','backgrounds','filters','core','expansion') {
    python -B "./content/check_$name.py" --game $Game
    if ($LASTEXITCODE) { throw "Catalog check failed for $name" }
}
./ui/test.ps1 -Game $Game
./content/test_content.ps1 -Game $Game
~~~

## Integration in the source projects

Compile one generated copy of each required helper into the assembly that renders the relevant UI. The test runners and JSON catalogs are build-time resources. The generated classes only depend on the existing game localization API and the .NET runtime.

~~~csharp
var caption = GnWars.RussianUi.Label("War Room");
var details = GnWars.RussianContent.Label("InnerSphereMap", "StarSystems", originalDescription);
var offer = GnWars.RussianContent.Label("InnerSphereMap", "Factions", originalLocalTemplate);
var tag = GnWars.RussianContent.Label("GN Core", "tags", "HPG Class A");
~~~

Translate the original local text at display time before substituting dynamic values. Pass the exact module and section from the catalog. For settings, use the setting ID followed by `/Name`, `/Tooltip` or `/` and the option ID. For backgrounds and starts, use the record ID and field path. For filters, match the tab, button and field path against `filters_ru.json`.

Both helpers return the original string for other languages, unknown input or early initialization. Refresh open views when the language changes. Keep IDs, game objects, player input, server text, save data and multiplayer messages untouched.

## Review notes

The [Russian terminology notes](content/Terminology.md) and individual `note` fields flag ambiguous source text. For example, some Night Gyr chassis descriptions repeat the Prime loadout, and some star system cards name another system. The catalogs keep separate contexts for the original strings. System names remain searchable in Latin script. The translation used local machine-assisted drafts for map and faction text followed by manual editing.

Please check Cyrillic fonts and clipping, especially in the hangar, faction offers and long descriptions. In an approved test build, compare an English and a Russian client through co-op invitations, deployment, mission results and a war map update. The offline checks do not exercise Unity or a server.
