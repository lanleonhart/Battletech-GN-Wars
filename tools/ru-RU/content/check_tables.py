"""Verify the shipped ru-RU entries against the reviewed translation pairs."""
from collections import Counter
from check_career import check, verify_text
from check_filters import read
from inventory import HERE

ROOT = HERE.parents[2]
EN = "CULTURE_EN_US"
RU = "CULTURE_RU_RU"
UI = {
    "CustomActivatableEquipment": "RU",
    "CustomAmmoCategories": "CAC/RU",
    "CustomUnits": "CU",
}


def main():
    ui = read(HERE / "token_ui_ru.json")
    check(set(ui) == set(UI), "Unexpected UI catalogs")
    count = 0
    for mod, directory in UI.items():
        path = ROOT / mod / "Localization" / directory / "Localization.json"
        current = read(path)
        # CustomUnits keeps its English strings in the same file.
        sources = [current] if mod == "CustomUnits" else [read(path.parents[1] / "Localization.json")]
        if mod == "CustomAmmoCategories":
            sources.append(read(path.parents[1] / "DE" / "Localization.json"))
        english = {}
        for source in sources:
            for row in source:
                if EN in row["Localization"]:
                    english.setdefault(row["Name"].upper(), row["Localization"][EN])
        keys = set()
        for pair in ui[mod]:
            key = pair["key"].upper()
            check(key not in keys, f"Duplicate fixture {mod}/{key}")
            keys.add(key)
            values = [r["Localization"] for r in current if r["Name"].upper() == key]
            check(len(values) == 1, f"Missing or ambiguous key {mod}/{key}")
            check(english.get(key) == pair["en"], f"English source changed for {key}")
            check(values[0].get(RU) == pair["ru"], f"Wrong translation for {key}")
            check(mod == "CustomUnits" or EN not in values[0], f"English override in Russian table for {key}")
            verify_text(pair["en"], dict(en=pair["en"], ru=pair["ru"]), key)
            count += 1

    # A single reviewed English string can serve several component keys.
    components = ROOT / "CustomAmmoCategories/Localization/Components/RU/Localization.json"
    pairs = read(HERE / "ammo_components_ru.json")
    by_text = {p["en"]: p["ru"] for p in pairs}
    check(len(by_text) == len(pairs), "Duplicate component fixture")
    hits = Counter()
    for row in read(components):
        values = row["Localization"]
        en = values.get(EN)
        if en not in by_text:
            continue
        # This existing legacy key has a different abbreviation for AMS.
        # Keep its own localized value alongside the newer equipment names.
        expected = by_text[en]
        if row["Name"] == "Weapon.AMS.Hydra.Name":
            check(en == "AMS", "Legacy Hydra source changed")
            expected = "СПРО"
        check(values.get(RU) == expected, "Wrong translation for " + row["Name"])
        hits[en] += 1
    check(hits.keys() == by_text.keys(), "Missing component strings")
    print(f"Checked {count} UI tokens and {sum(hits.values())} component records.")


if __name__ == "__main__":
    main()
