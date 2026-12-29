"""Verify GN Core review catalogs against the installed text. No game files are written."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

from check_career import check, verify_text
from inventory import HERE, SCOPE, decode, status, tables, text_fields

GROUPS = {
    "argo_ru.json": ["provisions", "provision-rules.json", "maintenance-rules.json",
                     "medical-rules.json", "StreamingAssets/data/shipUpgrades"],
    "contracts_ru.json": ["contracts", "events"],
    "tags_ru.json": ["tags", "abilities", "designmask", "piloting_classes",
                     "StreamingAssets/data/ammunitionBox"],
}


def sources(game, section, dictionaries, mod="GN Core"):
    root = game / "Mods" / mod / section
    paths = [root] if root.is_file() else sorted(root.rglob("*.json"))
    check(paths, f"Missing section {section}")
    texts = Counter()
    for path in paths:
        if path.name.lower() in ("mod.json", "modstate.json"):
            continue
        try:
            doc, kind = decode(path)
        except json.JSONDecodeError:
            # One orphaned value in the stock MG file in 0.5.47. Extract display
            # fields in memory only. Keep the inventory warning for the pack author.
            raw = path.read_text(encoding="utf-8-sig")
            broken = '], : "MG",'
            if (mod, section, path.name) != ("GNToolsOfWar", "holder", "Weapon_MachineGun_MachineGun_0-STOCK.json") or raw.count(broken) != 1:
                raise
            doc, kind = json.loads(raw.replace(broken, "],")), "display-only"
        if kind == "blank":
            check((mod, section, path.name) == ("GNToolsOfWar", "Weapon", "AmmoCategory.json"), f"Unexpected empty file: {path}")
            continue
        if mod == "GN Difficulty Settings":
            # GN-only options are bound by ID in career_ru.json, including ambiguous
            # entries like "Normal" whose translations depend on the setting.
            doc["difficultyList"] = [s for s in doc["difficultyList"] if not s["ID"].startswith("diff_gn_")]
        for field, en in text_fields(doc, mod, section):
            if status(en, *dictionaries) == "review":
                texts[en] += 1
    return texts


def validate(rows, expected, section):
    check(isinstance(rows, list), section + ": expected list")
    result = {}
    for i, row in enumerate(rows):
        label = f"{section}[{i}]"
        check({"en", "ru"} <= set(row) <= {"en", "ru", "note"}, label + ": invalid fields")
        en, ru = row["en"], row["ru"]
        check(en in expected and en not in result, label + ": changed, unknown or duplicate source")
        if en == ru:
            check(isinstance(row.get("note"), str) and row["note"].strip(), label + ": explain unchanged entry")
        else:
            verify_text(en, {"en": en, "ru": ru}, label)
            breaks = lambda text: re.findall(r"\r\n|\r|\n|\\n", text)
            check(breaks(en) == breaks(ru), label + ": altered line endings")
        result[en] = ru
    check(set(result) == set(expected), section + ": missing entries " + str(len(set(expected) - set(result))))
    return result


def run(game, folder):
    dictionaries = tables(game, folder)[:3]
    sections = [s for group in GROUPS.values() for s in group]
    check(Counter(sections) == Counter(SCOPE["GN Core"]), "Check the list of GN Core sections")
    values, occurrences, translated, original = set(), 0, 0, 0
    for name, sections in GROUPS.items():
        data = json.loads((HERE / name).read_text(encoding="utf-8-sig"))
        check(set(data) == set(sections), name + ": wrong sections")
        for section in sections:
            expected = sources(game, section, dictionaries)
            pairs = validate(data[section], expected, section)
            values.update(pairs)
            occurrences += sum(expected.values())
            kept = sum(en == ru for en, ru in pairs.items())
            translated += len(pairs) - kept
            original += kept
            print(f"{section}: {len(pairs)} keys, {kept} intentionally unchanged")
    print(f"GN Core: {len(values)} distinct inputs, {occurrences} occurrences, "
          f"{translated} translated section entries, {original} retained.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, required=True)
    parser.add_argument("--dictionaries", type=Path, default=HERE.parent)
    args = parser.parse_args()
    run(args.game, args.dictionaries)
