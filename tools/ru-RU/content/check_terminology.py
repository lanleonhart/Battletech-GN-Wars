"""Regression checks for localized lore and equipment names in GN Wars 0.5.47."""
import re
import sys
from check_career import check
from check_filters import read
from generate_content import entries
from inventory import HERE

# Also run the UI generator's exact duplicate, formatting and tag checks.
sys.path.insert(0, str(HERE.parent / "ui"))
from generate import load as ui_strings

# English trigger and acceptable Russian stems (including case endings).
# These are guards against common translation mistakes, not proof of canon.
TERMS = r"""Star League|зв[её]здн\w* лиг|СОЗЛ|Лиги|Лиг[аеуы]
Reunification War|воссоединительн
Succession Wars?|за престол
First Exodus|перв\w* исход
Draconis Combine|синдикат
Federated Suns|федераци\w* солнц
Lyran Commonwealth|лиранск
Lyran Alliance|лиранск\w* альянс
Free Worlds League|лиг\w* свободн\w* миров
Inner Sphere|внутренн\w* сфер|\bВС\b
Deep Periphery|дальн\w* перифери
Rim Worlds Republic|окраинн\w* миров
Outworlds Alliance|внешн\w* миров
Hanseatic League|ганзейск\w* лиг
Magistracy of Canopus|канопус
Capellan Confederation|капелланск
Taurian Concordat|таурианск
House Davion|давион
House Kurita|курит
House Steiner|штайнер
House Liao|ляо
House Marik|марик
MechWarrior|мехвоин
HPG|гпг|HPG
ComStar|комстар
batchall|батчалл
freeborn|вольнорожд
trueborn|истиннорожд
SLDF|СОЗЛ|сил\w* обороны
Lance|копь|копе|копё|Лэнс|Lance
Clan Wolf|волк
Clan Jade Falcon|нефритов
Clan Ghost Bear|призрачн
Clan Smoke Jaguar|дымчат
Great Houses|велики\w* дом
Age of War|эпох\w* войны
Solaris|солярис|Solaris
exile|изгнан|ссыл|сосла|изгна
LosTech|утрачен|утерян|лостех|Lostech
WarShip|корабл
DropShip|десантн
JumpShip|транспортн
PPC|ПИЧ|PPC
LRM|РБД|LRM|большой дальности
SRM|РМД|SRM|малой дальности|ближнего боя
Gauss|Гаус|Gauss
Wolf's Dragoons|волчь\w* драгун
OmniMech|омни-мех|OmniMech
Nicholas Kerensky|Никола(?:й|ем|я) Керенск
New Delphi Compact|Нов\w+ Дельфийск
Circinus Federation|Федераци\w* Циркуля
Explorer Corps|корпус\w* исследователей
K-F drive|Кирни-Футиды
Double heat sinks?|двойн\w* радиатор|ДР|радиатор\w* \(Д\)"""


def all_pairs():
    yield from entries()
    for name in ("ammo_components_ru.json", "token_ui_ru.json"):
        yield from custom_pairs(name, read(HERE / name))
    for en, ru in ui_strings(HERE.parent).items():
        yield "UI", "captions", dict(en=en, ru=ru)


def custom_pairs(name, obj):
    if isinstance(obj, dict):
        if "en" in obj and "ru" in obj:
            yield name, "tokens", obj
        else:
            for v in obj.values():
                yield from custom_pairs(name, v)
    elif isinstance(obj, list):
        for v in obj:
            yield from custom_pairs(name, v)


def check_transmission(source, target):
    lines = target.split(r"\r\n")
    if source.startswith("High from the void above,"):
        check("".join(line[0] for line in lines if line and not line.startswith("—")) ==
              "ОНПРИХОДИТ", "Broken acrostic")
    if "Case 5579-124b" in source:
        check(source.split(r"\r\n")[0] == lines[0] and "5579-124b" in target, "Altered transmission")
    check(source.count(r"\r\n") == target.count(r"\r\n"), "Changed escaped breaks")


def main():
    terms = [line.split("|", 1) for line in TERMS.splitlines()]
    rules = [(name, re.compile(r"\b" + name + r"\b", re.I), re.compile(expected, re.I))
             for name, expected in terms]
    seen, pairs, tested, matches = set(), 0, 0, 0
    issues = []
    for mod, scope, pair in all_pairs():
        en, ru = pair["en"], pair["ru"]
        pairs += 1
        label = f"{mod}/{scope} {en[:65]!r}"
        if mod == "InnerSphereMap":
            check_transmission(en, ru)
            for pattern in (r"^\s*", r"\s*$"):
                check(re.search(pattern, en).group() == re.search(pattern, ru).group(), label + " spacing")
        clean = re.sub(r"\\[rn]", " ", ru)
        if re.search(r"[\u3400-\u9FFF\uFFFD]|[A-Za-z][А-Яа-яЁё]|[А-Яа-яЁё][A-Za-z]", clean):
            issues.append(label + " mixed script or damaged text")
        if re.search(r"(?i)\bсенсори\b|дэвион|омнимех|войн\w* за наследство", ru):
            issues.append(label + " spelling")
        hits = 0
        for term, key, translation in rules:
            if key.search(en):
                seen.add(term)
                hits += 1
                if not translation.search(ru):
                    issues.append(label + " review " + term)
        tested += bool(hits)
        matches += hits
    check(not issues, "\n".join(issues))
    print(f"Checked {pairs} pairs, {len(seen)} term rules matched {matches} times in {tested} pairs.")


if __name__ == "__main__":
    main()
