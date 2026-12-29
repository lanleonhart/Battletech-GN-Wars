"""Verify exact references and translation invariants. Does not write any files."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
from inventory import CAREER_PATH, HERE, CYR

TOKEN = re.compile(r"\{[^{}]*\}|__/[^/\n]+/__|\[\[[^,\n]+,|\]\]")
TAGS = re.compile(r"<[/#a-zA-Z][^<>]*>")


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def numbers(text):
    grouped = re.sub(r"(?<=\d)[, \u00a0\u202f](?=\d{3}\b)", "", text)
    # Historical year ranges are unsigned in both typographic conventions.
    grouped = re.sub(r"\b([2-3]\d{3})[-–](?=\d{2}(?:\d{2})?\b)", r"\1 ", grouped)
    # Distinguish date prefixes and missile rack labels from signed stat changes.
    grouped = re.sub(r"\b(?:mid|early|late|pre|post)-(?=\d{4}s?\b|\d{1,2}(?:st|nd|rd|th)\b)", "", grouped, flags=re.I)
    grouped = re.sub(r"\b(LRM|SRM|MRM|ATM|MML|РБД|РМД|РСД|АП|AC)[-‑](?=\d)", r"\1 ", grouped, flags=re.I)
    return [n.replace(",", ".") for n in re.findall(r"[+-]?\d+(?:[.,]\d+)?%?", grouped)]


def verify_text(source, pair, label):
    check(set(pair) == {"en", "ru"} and pair["en"] == source, label + ": changed source")
    target = pair["ru"]
    check(isinstance(target, str) and target.strip(), label + ": missing Russian")
    check(not re.search("[a-zA-Z]", source) or CYR.search(target), label + ": no Cyrillic")
    check(Counter(TOKEN.findall(source)) == Counter(TOKEN.findall(target)), label + ": placeholders")
    check(TAGS.findall(source) == TAGS.findall(target), label + ": markup")
    check(source.count("\n") == target.count("\n"), label + ": line breaks")
    # One pirate greeting in 0.5.47 has a stray zero in "to0". Keep its
    # exact lookup key and ignore only this typo when comparing quantities.
    numeric_source = source.replace("Ahoy Commander, it's good to0 see you again.",
                                    "Ahoy Commander, it's good to see you again.")
    check(numbers(TOKEN.sub("", numeric_source)) == numbers(TOKEN.sub("", target)), label + ": numbers")
    return int(source == target)


def indexed(rows):
    result = {}
    for row in rows:
        key = row["ID"]
        check(key and key not in result, "Empty or duplicate ID")
        result[key] = row
    return result


def verify(source, catalog):
    check(catalog["source"] == CAREER_PATH, "Unexpected input file")
    groups = indexed(g for g in source["difficultyList"] if g["ID"].startswith("diff_gn_"))
    translated = indexed(catalog["settings"])
    check(groups and groups.keys() == translated.keys(), "GN setting IDs changed")
    options = unchanged = 0
    for key, group in groups.items():
        target = translated[key]
        check(set(target) == {"ID", "Name", "Tooltip", "Options"}, key + ": unexpected fields")
        for field in ("Name", "Tooltip"):
            unchanged += verify_text(group[field], target[field], key + "." + field)
        choices = indexed(group["Options"])
        variants = indexed(target["Options"])
        check(choices.keys() == variants.keys(), key + ": option IDs changed")
        for item, choice in choices.items():
            check(set(variants[item]) == {"ID", "Name"}, item + ": unexpected fields")
            unchanged += verify_text(choice["Name"], variants[item]["Name"], item + ".Name")
        options += len(choices)
    return len(groups), options, unchanged


if __name__ == "__main__":
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--game", type=Path, required=True)
    path = arg.parse_args().game / "Mods" / CAREER_PATH
    original = json.loads(path.read_text("utf-8-sig"))
    pairs = json.loads((HERE / "career_ru.json").read_text("utf-8-sig"))
    groups, choices, same = verify(original, pairs)
    print(f"Passed: {groups} settings, {choices} options, {groups*2 + choices} fields, {same} unchanged.")
