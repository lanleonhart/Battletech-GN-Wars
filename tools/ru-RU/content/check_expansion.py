"""Verify the additional mod catalogs against the on-disk display fields."""
import argparse
from pathlib import Path
from check_career import check
from check_core import sources, validate
from check_filters import read
from inventory import HERE, SCOPE, tables

CATALOGS = {
    "combat_ru.json": ["CBTBehaviorsEnhanced", "IRTweaks", "LowVisibility", "MissionControl"],
    "deployment_ru.json": ["BiggerDrops", "CustomAmmoCategories", "CustomComponents", "CustomUnits",
                           "GN Turrets", "GN Vehicles", "MechAffinity"],
    "difficulty_ru.json": ["GN Difficulty Settings"],
    "modules_ru.json": ["GNWarsMechModules"],
    "perks_ru.json": ["QoLs"],
    "engineering_ru.json": ["MechEngineer"],
    "gntech_ru.json": ["GNTech"],
    "weapons_ru.json": ["GNToolsOfWar"],
    "clan_mechs_ru.json": ["Clan Mechs"],
    "is_mechs_ru.json": ["IS-Mechs"],
    "map_ru.json": ["InnerSphereMap"],
}


def run(game, folder, files=None):
    dictionaries = tables(game, folder)[:3]
    originals, covered, total, kept = set(), 0, 0, 0
    for name in files or CATALOGS:
        data = read(HERE / name)
        check(set(data) == set(CATALOGS[name]), name + ": missing or unexpected mods")
        for mod in CATALOGS[name]:
            check(set(data[mod]) == set(SCOPE[mod]), mod + ": unexpected sections")
            distinct, count, unchanged = set(), 0, 0
            for section, rows in data[mod].items():
                label = mod + "/" + section
                expected = sources(game, section, dictionaries, mod)
                pairs = validate(rows, expected, label)
                distinct.update(pairs)
                count += len(pairs)
                covered += sum(expected.values())
                unchanged += sum(a == b for a, b in pairs.items())
            originals.update(distinct)
            kept += unchanged
            total += count
            print(f"{mod}: {len(distinct)} distinct sources, {count - unchanged} translated, {unchanged} retained")
    print(f"{len(originals)} distinct inputs, {covered} occurrences, {total} section entries, "
          f"{total - kept} translations and {kept} retained.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, required=True)
    parser.add_argument("--dictionaries", type=Path, default=HERE.parent)
    parser.add_argument("--only", choices=CATALOGS, action="append")
    args = parser.parse_args()
    run(args.game, args.dictionaries, args.only)
