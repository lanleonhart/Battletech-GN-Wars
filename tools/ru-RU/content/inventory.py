"""Read-only inventory of selected GN Wars 0.5.47 content. Python 3.11, stdlib."""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
CAREER_PATH = "GN Difficulty Settings/StreamingAssets/data/constants/CareerDifficultySettings.json"
DATA = "StreamingAssets/data/"

# Only packaged content paths. Never walk the Mods root, account folders, logs or saves.
SCOPE = {
    "GN Difficulty Settings": [DATA+"constants/CareerDifficultySettings.json", DATA+"constants/DifficultySettings.json"],
    "GNStart": ["Starters_Theme"],
    "GN Backgrounds": ["BackgroundAncestry", "BackgroundCareer", "BackgroundYouth", "backgroundEvent",
                       "backgroundquestions", "descriptions"],
    "GN Core": ["contracts", "events", "tags", "designmask", "provisions", "abilities", "piloting_classes",
                "maintenance-rules.json", "medical-rules.json", "provision-rules.json",
                DATA+"ammunitionBox", DATA+"shipUpgrades"],
    "GNToolsOfWar": ["Ammobox", "Ammunition", "AttachmentDefs", "holder", "Upgrades", "Weapon", "Weapons Clan"],
    "GNWarsMechModules": ["Actuators", "Armor", "Cockpit", "ECM", "Engines", "Gyro", "HeatSinks", "Jumpjets",
                          "Melee", "Structure", "Upgrades", "VanillaModules", DATA+"ammunitionBox", DATA+"jumpjets"],
    "GNTech": ["Chassis", "Cockpit", "designmask", "DLC-heavymetal", "engine_parts", "internals",
               "JumpJets", "Mech", "ms-internals", "Weapons", "StreamingAssets"],
    "GN Vehicles": ["DLCVehicles", "Internals", "VehicleChassisDef", "VehicleDef", "VehicleEngines", "VehicleCooling"],
    "GN Turrets": ["Turret", "TurretChassis", DATA+"turrets", DATA+"turretChassis"],
    "InnerSphereMap": ["StarSystems", "Factions", DATA+"factions"],
    "Clan Mechs": ["chassis", "mech", "OmniMechs"],
    "IS-Mechs": ["Chassis", "Mech", "GenChas", "GenMech", "DLCMechs", "VanillaMechs"],
    "BiggerDrops": ["shipUpgrades", "statdesc"],
    "CustomFilters": ["GNWarsTabs.json"],
    "CustomComponents": ["data"],
    "CustomUnits": ["ability", "drop_classes", "drop_decorations", "drop_lances", "drop_layouts",
                    "drop_slots", "hangardefs", "piloting_classes"],
    "CustomAmmoCategories": ["abilities"],
    "MechEngineer": ["bonusDescriptions", "data", "categories", "defaults/internals", DATA+"descriptions"],
    "MechAffinity": ["AffinityDefs"],
    "QoLs": ["PilotPerkOverhaul/PilotPerks", "PilotPerkOverhaul/tags", "SkillBasedInit/mod_localized_text.json"],
    "CBTBehaviorsEnhanced": ["mod_localized_text.json"],
    "IRTweaks": ["simGameStatDesc", "mod_localized_text.json"],
    "LowVisibility": ["mod_localized_text.json"],
    "MissionControl": ["dialogue"],
}
LOCALIZATION_DIRS = ["CustomActivatableEquipment", "CustomAmmoCategories", "CustomUnits",
                     "CustomVoices", "MechEngineer"]
TOKEN = re.compile(r"__/([^/\r\n]+)/__")
CYR = re.compile("[а-яё]", re.I)
ID = re.compile(r"^[A-Za-z0-9.:-]+(?:_[A-Za-z0-9.:-]+)+$")
JSONC = re.compile(r'"(?:\\.|[^"\\])*"|//[^\r\n]*|/\*.*?\*/|,(?=\s*[}\]])', re.S)


def decode(path):
    text = path.read_text(encoding="utf-8-sig")
    if not text.strip():
        return None, "blank"
    try:
        return json.loads(text), "json"
    except json.JSONDecodeError:
        # Allow comments and trailing commas only outside JSON strings.
        text = JSONC.sub(lambda m: m[0] if m[0].startswith('"') else " ", text)
        text = JSONC.sub(lambda m: m[0] if m[0].startswith('"') else " ", text)
        return json.loads(text), "jsonc"


def normalize(text):
    # Approximation of BattleTech's CaseInsensitiveIgnoresWhitespaceStringComparer.
    # CSV matches are review hints, never evidence of a translated screen.
    if text.startswith("_"):
        return text
    text = text.lower().replace(",", "^").replace(".", "*").replace("\n", "newline").replace("\\n", "newline")
    text = re.sub(r"\s+", "", text)
    text = re.sub(r"\[\[[\w.\[\]]+,|\]\]|<.+?>|[–—‘’․…é•\"']", "", text)
    return re.sub(r"\\303\\266", "ö", text).replace("\\", "")


def tables(game, dictionaries):
    path = game / "BattleTech_Data/StreamingAssets/data/localization/strings_ru-RU.csv"
    with path.open(encoding="utf-8-sig", newline="") as stream:
        vanilla = {row[0] for row in csv.reader(stream) if len(row) >= 2 and row[0] and CYR.search(row[1])}
    draft = set()
    for name in ("gn.tsv", "company.tsv", "ui.tsv", "coop.tsv"):
        tsv = dictionaries / name
        if tsv.is_file():
            draft.update(row.split("\t")[0].replace("\\n", "\n") for row in tsv.read_text("utf-8-sig").splitlines() if "\t" in row)
        else:
            print(f"{name} missing. Draft matching is incomplete.")
    russian, catalogs = set(), []
    for mod in LOCALIZATION_DIRS:
        base = game / "Mods" / mod
        files = sorted(base.rglob("Localization.json"))
        keys, ru, cyr, english, values, variants = set(), set(), set(), {}, {}, set()
        for file in files:
            data, _ = decode(file)
            for entry in data:
                key = entry["Name"].upper()
                keys.add(key)
                en = entry["Localization"].get("CULTURE_EN_US")
                if en:
                    english.setdefault(key, en)
                value = entry["Localization"].get("CULTURE_RU_RU") or ""
                if value.strip():
                    if values.setdefault(key, value) != value:
                        variants.add(key)
                    ru.add(key)
                    if CYR.search(values[key]):
                        cyr.add(key)
        identical = sum(english.get(key) == value for key, value in values.items())
        catalogs.append([mod, len(files), len(keys), len(ru), len(cyr), identical, len(variants)])
        russian.update(cyr)
    return vanilla, draft, russian, catalogs


def strings(doc, path=""):
    if isinstance(doc, dict):
        if doc.get("PlayerVisible") is False or doc.get("Visible") is False:
            return
        for name, value in doc.items():
            yield from strings(value, path + "." + name if path else name)
    elif isinstance(doc, list):
        for value in doc:
            yield from strings(value, path + "[]")
    elif isinstance(doc, str):
        yield path, doc


TOP = set("OptionName OptionDescription BioDescription Intro StockRole YangsThoughts ShortDesc contractName "
          "shortDescription longDescription AssignedCastDescription FriendlyName quirkName description Description "
          "TooltipCaption Details setResult positiveResult negativeResult temporalSetResult temporalNegativeResult "
          "temporalPositiveResult infinitivePositiveResult infinitiveSetResult infinitiveNegativeResult".split())
FIELDS = set("objectiveList[].title objectiveList[].description contractObjectiveList[].title "
             "dialogueList[].dialogueContent[].words enumerationValueList[].FriendlyName "
             "Settings[].Short Settings[].Long Settings[].Full Settings[].Description Settings[].TooltipCaption "
             "difficultyList[].Name difficultyList[].Tooltip difficultyList[].Options[].Name "
             "affinityData.affinityLevels[].levelName affinityData.affinityLevels[].description "
             "affinityData.affinityLevels[].decription affinityData.decription "
             "Custom.ActivatableComponent.ButtonName Modes[].UIName Modes[].Description modes[].UIName "
             "Custom.DynamicSlots.NameText Custom.DynamicSlots.BonusAText".split())
FACTION = set("ReputationStatements[] MissionSuccessStatements[] GoodFaithFailureStatements[] BadFaithFailureStatements[] "
              "MissionSuccessStatement GoodFaithFailureStatement BadFaithFailureStatement".split())


def text_fields(doc, mod, section):
    for field, value in strings(doc):
        if not value.strip():
            continue
        if field.startswith("objectiveList[].") and re.match(r"\s*(?:\(hidden\)|hidden objective)", value, re.I):
            continue
        if mod == "MissionControl":
            yield "dialogue[]", value
        elif section.endswith("mod_localized_text.json"):
            yield "localized_text", value
        elif mod == "CustomFilters" and field in ("[].Caption", "[].Buttons[].Text", "[].Buttons[].Tooltip"):
            yield field, value
        elif mod == "GNStart" and field == "Instructions[].Value.Name":
            yield field, value
        elif mod == "GN Core" and section.endswith("-rules.json"):
            if field in {"systems[].name", "supplies[].name", "climates[].name"} or (
                    field.startswith("categories.") and field.endswith(".name")):
                yield "rules.name", value
        elif mod == "InnerSphereMap" and field in FACTION:
            yield field, value
        elif field in TOP or field in FIELDS or field.endswith("Description.Details"):
            yield field, value
        elif field in ("Description.Name", "Description.UIName", "Name"):
            # Never collect proper names, faction/system keys, technical tags or chassis/model designations.
            if mod in ("InnerSphereMap", "IS-Mechs", "Clan Mechs", "GN Vehicles", "GN Turrets") or section in (
                    "tags", "PilotPerkOverhaul/tags", "Mech", "Chassis"):
                continue
            if field == "Name" and not section.endswith("descriptions"):
                continue
            if field == "Description.Name" and isinstance(doc.get("Description"), dict) and doc["Description"].get("UIName"):
                continue
            yield field, value
        elif field.endswith(".Description.Name"):
            yield field, value


def status(s, vanilla, draft, russian):
    refs = TOKEN.findall(s)
    if refs:
        if all(r.upper() in russian for r in refs) and not re.search("[a-zA-Z]", TOKEN.sub("", s)):
            return "token_ru"
        return "token_review"
    if CYR.search(s):
        return "cyrillic"
    if not re.search(r"[a-zA-Z]", s) or ID.fullmatch(s) or re.fullmatch(r"[xX]\d+", s):
        return "skip"
    if normalize(s) in vanilla:
        return "csv_ru"
    if s in draft:
        return "draft"
    return "review"


def scan_one(job):
    mod, section, path = job
    try:
        doc, kind = decode(path)
        return mod, section, kind, list(text_fields(doc, mod, section)) if doc else [], ""
    except (ValueError, UnicodeError, OSError) as exc:
        return mod, section, "unread", [], type(exc).__name__ + " line " + str(getattr(exc, "lineno", "-"))


def write_rows(filename, rows):
    with (HERE / filename).open("w", encoding="utf-8-sig", newline="") as stream:
        csv.writer(stream, delimiter="\t", lineterminator="\n").writerows(rows)


def scan(game, dictionaries, workers):
    vanilla, draft, russian, catalogs = tables(game, dictionaries)
    jobs = []
    for mod, sections in SCOPE.items():
        for section in sections:
            directory = game / "Mods" / mod / section
            if not directory.exists():
                raise FileNotFoundError(f"Missing content section {mod}/{section}")
            paths = [directory] if directory.is_file() else sorted(directory.rglob("*.json"))
            jobs.extend((mod, section, path) for path in paths if path.name.lower() not in ("mod.json", "modstate.json"))
    totals, unique, fields = defaultdict(Counter), defaultdict(set), defaultdict(Counter)
    exceptions = [["mod", "section", "file", "problem"]]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for job, (mod, section, kind, entries, error) in zip(jobs, pool.map(scan_one, jobs)):
            if kind in ("blank", "unread"):
                exceptions.append([mod, section, job[2].name, error or kind])
            groups = [(mod, section), (mod, "*"), ("*", "*")]
            for group in groups:
                totals[group][kind] += 1
            for field, text in entries:
                state = status(text, vanilla, draft, russian)
                if state == "skip":
                    continue
                fields[mod, section, field][state] += 1
                for group in groups:
                    totals[group][state] += 1
                    if state == "review":
                        unique[group].add(text)
    columns = ["cyrillic", "token_ru", "token_review", "csv_ru", "draft", "review"]
    head = ["mod", "section", "json", "jsonc", "blank", "unread"] + columns + ["unique_review"]
    rows = [head] + [[*key] + [counter[col] for col in head[2:-1]] + [len(unique[key])]
                     for key, counter in sorted(totals.items())]
    write_rows("inventory.tsv", rows)
    write_rows("fields.tsv", [["mod", "section", "field"] + columns] +
               [[*key] + [counter[col] for col in columns] for key, counter in sorted(fields.items())])
    write_rows("translations.tsv", [["mod", "catalogs", "keys", "ru_values", "ru_cyrillic", "ru_equals_en", "variants"]] + catalogs)
    write_rows("exceptions.tsv", exceptions)
    print(dict(zip(head, rows[1])))
    print(f"Selected {len(jobs)} JSON files in {len(SCOPE)} content groups. {len(russian)} Russian token keys.")


if __name__ == "__main__":
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--game", type=Path, required=True)
    arg.add_argument("--dictionaries", type=Path, default=HERE.parent)
    arg.add_argument("--workers", type=int, default=8, choices=range(1, 17))
    opts = arg.parse_args()
    scan(opts.game, opts.dictionaries, opts.workers)
