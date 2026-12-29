"""Read-only validation of the GN Wars filter catalogue against the installed tabs."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
SOURCE = "CustomFilters/GNWarsTabs.json"
EXPECTED = {"Caption": 4, "Text": 4, "Tooltip": 37}
SPECIAL = re.compile(r"<[^>]*>|\{[^}]*\}|\[\[.*?\]\]|__/.*?/__|\d+|[\r\n\t]")


def check(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(items):
    result = {}
    for key, value in items:
        check(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object)


def verify(source, catalog):
    """Match by path, not icon: missile buttons have duplicate icons, no explicit IDs."""
    check(set(catalog) == {"version", "source", "tabs"}, "Unexpected catalogue format")
    check(catalog["source"] == SOURCE, "Unexpected source path")
    check(isinstance(source, list) and isinstance(catalog["tabs"], list), "Expected tabs")
    check(len(source) == len(catalog["tabs"]), "Changed tab count")
    counts = Counter()

    def compare(original, translated, path, text_fields):
        check(isinstance(original, dict) and isinstance(translated, dict), path)
        check(original.keys() == translated.keys(), f"{path}: missing or extra keys")
        for key, value in original.items():
            label = f"{path}.{key}"
            target = translated[key]
            if key == "Buttons" and "Caption" in text_fields:
                check(isinstance(value, list) and isinstance(target, list), label)
                check(len(value) == len(target), f"{label}: changed button count")
                for i, button in enumerate(value):
                    compare(button, target[i], f"{label}[{i}]", ("Text", "Tooltip"))
            elif key in text_fields:
                check(isinstance(target, dict) and set(target) == {"en", "ru"}, label)
                check(isinstance(value, str) and target["en"] == value, f"{label}: changed source")
                ru = target["ru"]
                check(isinstance(ru, str) and ru == ru.strip() and re.search("[А-Яа-яЁё]", ru),
                      f"{label}: missing or malformed Russian")
                check(SPECIAL.findall(value) == SPECIAL.findall(ru), f"{label}: unexpected tokens")
                counts[key] += 1
            else:
                # Match all IDs, category lists (including repeats), tags and icons.
                check(json.dumps(value, sort_keys=True) == json.dumps(target, sort_keys=True),
                      f"{label}: changed identifier or filter")

    for i, tab in enumerate(source):
        compare(tab, catalog["tabs"][i], f"tabs[{i}]", ("Caption",))
    check(counts == EXPECTED, f"Unexpected text field counts: {dict(counts)}")
    return counts


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, required=True)
    parser.add_argument("--catalog", type=Path, default=HERE / "filters_ru.json")
    args = parser.parse_args()
    counts = verify(read(args.game / "Mods" / SOURCE), read(args.catalog))
    print(f"Passed: {counts['Caption']} captions, {counts['Text']} labels, "
          f"{counts['Tooltip']} tooltips, {sum(counts.values())} fields. IDs and filters unchanged.")
