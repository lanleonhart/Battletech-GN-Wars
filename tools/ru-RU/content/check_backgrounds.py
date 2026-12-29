"""Verify sources, UI field paths, record IDs, tags and coverage. Read only."""
import argparse
import json
import re
from pathlib import Path
from check_career import verify_text, check
from inventory import HERE, SCOPE, decode, text_fields, status, tables

FILES = {"GN Backgrounds": "backgrounds_ru.json", "GNStart": "start_ru.json"}


def verify_record(mod, doc, rec, reviewed):
    check(set(rec) == {"id", "fields"}, "Unexpected record fields")
    key = rec["id"]
    if mod == "GNStart":
        check(doc["TargetID"] == "CareerDifficultySettings" and len(doc["Instructions"]) == 1, key)
        patch = doc["Instructions"][0]
        check("diff_startingplanet" in patch["JSONPath"] and patch["Action"] == "ArrayAdd", key)
        check(patch["Value"]["ID"] == key, key + ": option ID")
        check(set(rec["fields"]) == {"Instructions[0].Value.Name"}, key + ": unexpected start fields")
    else:
        check((doc.get("Description") or doc)["Id"] == key, key + ": background ID")
        if key == "CommanderGearEventMerchant":
            opt = doc["Options"]
            check(len(opt) == 1 and opt[0]["Description"]["Id"] == "outcome_0", key + ": option ID")
            outcomes = opt[0]["ResultSets"]
            check(len(outcomes) == 1 and outcomes[0]["Description"]["Id"] == "outcome_0_0", key + ": outcome ID")
    for path, pair in rec["fields"].items():
        check(path in reviewed, key + "." + path + ": not an eligible display field")
        text = reviewed[path]
        if text == "AWACS":
            check(pair == {"en": text, "ru": text}, key + ": preserve acronym")
        else:
            verify_text(text, pair, key + "." + path)
        check(re.findall(r"\r\n|\r|\n", text) == re.findall(r"\r\n|\r|\n", pair["ru"]), key + ": newlines")


def run(game, dictionaries):
    vanilla, draft, russian, _ = tables(game, dictionaries)
    for mod, name in FILES.items():
        catalog = json.loads((HERE / name).read_text("utf-8-sig"))
        check(catalog["mod"] == mod, name + ": wrong mod")
        records = catalog["records"]
        keys, all_files, candidates = set(), set(), set()
        count = 0
        root = game / "Mods" / mod
        for section in SCOPE[mod]:
            for path in sorted((root / section).rglob("*.json")):
                if path.name.lower() in ("mod.json", "modstate.json"):
                    continue
                relative = path.relative_to(root).as_posix()
                all_files.add(relative)
                doc, _ = decode(path)
                record = records[relative]
                check(record["id"] not in keys, name + ": duplicate record ID")
                keys.add(record["id"])
                fields = {}
                for field, en in text_fields(doc, mod, section):
                    field = field.replace("[]", "[0]")
                    check(field not in fields, relative + ": ambiguous list path")
                    fields[field] = en
                    if status(en, vanilla, draft, russian) == "review":
                        check(field in record["fields"], relative + "." + field + ": uncovered")
                        candidates.add(en)
                verify_record(mod, doc, record, fields)
                count += len(record["fields"])
        check(all_files and all_files == set(records), name + ": source file set changed")
        print(f"{mod}: {len(keys)} IDs, {count} fields, all {len(candidates)} distinct review candidates covered.")


if __name__ == "__main__":
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--game", type=Path, required=True)
    arg.add_argument("--dictionaries", type=Path, default=HERE.parent)
    options = arg.parse_args()
    run(options.game, options.dictionaries)
