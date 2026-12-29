# GN Wars Russian UI source for maintainer review

The only file to compile into the game-facing projects is **RussianUi.cs**. Link it into each existing project that needs the helper, such as GNCore and CoopMissions. The class is internal to each assembly. It uses the project's normal reference to BattleTech's Assembly-CSharp.dll. The translation code has no file or network access and adds no Harmony patches, external libraries or runtime data files.

## Integrating labels

Call the helper only where a fixed, English UI label or template is rendered. The following examples use illustrative local variables.

~~~csharp
using GnWars;

title.text = RussianUi.Label("GN WARS COMMAND CONSOLE");
caption.text = RussianUi.Label("War Room");
summary.text = string.Format(RussianUi.Label("{0} of {1} units"), ready, total);
~~~

For F9, keep English tab IDs in registration, selection, comparisons, callbacks and object names. Translate only the caption assigned to the text component. For a button with a known internal key, the separation can look like this.

~~~csharp
const string key = "War Room";
bool selected = currentTab == key;
tabCaption.text = RussianUi.Label(key);
~~~

Use the same pattern for GNCore's MultiplayerTab, WarRoomTabs, OrbitalBoard, BaseTab and ShipStatusWindow and for the CoopMissions invitation and party screens. If one function uses a label both to name an object and draw text, translate at the final text assignment. Pass a format template through Label before inserting data. Leave names, chat, user input, invite codes, network messages, save data, diagnostics and gameplay values outside the helper. It cannot infer whether a supplied string came from a player.

The helper checks the public game language on every call. It returns the original string before initialization, in all languages except Russian, and for unknown labels. Matching is exact and case-sensitive, including spaces, markup and line breaks. It never searches inside a larger message. Rebuild an open view after changing the game language to refresh its existing captions.

## Rebuilding and verifying

Keep the five TSV files one directory above this folder. From that parent directory on Windows, set `$Game` to your BATTLETECH installation directory, then run

~~~powershell
python -B .\ui\generate.py
python -B .\ui\generate.py --check
& .\ui\test.ps1 -Game $Game
~~~

For another dictionary directory, pass --dictionaries to the generator and -Dictionaries to the test script. Use Python 3.11 for generation and verification. The test script uses the Windows .NET Framework compiler. It runs a separate process against the installed game's CSVStringsProvider with an in-memory culture selector. It does not start Unity or load a save. Keep OfflineTest.cs and the test output under out/ outside the game projects.

The generator checks the original format placeholders, rich text tags and line breaks. For duplicate exact keys, the first source wins in the order gn.tsv, coop.tsv, map.tsv, ui.tsv, company.tsv. Conflicting translations are reported. The generator also supplies the title-case Multiplayer and uppercase PLAYER keys used in the UI.

For captions followed by a variable, keep the separator outside the fixed text. For example, use `RussianUi.Label("War Map as of") + " " + time`. This preserves whitespace and prevents a timestamp or a player name from entering the lookup.

## Release checks

Verify layout, truncation and Cyrillic font coverage in the game. Compare Russian and English clients in an authorized test build, including F9 tab selection, joining a party, and map notifications. The offline checks do not establish multiplayer compatibility. Distribute integrated code through the maintainers' normal build and approval process.
