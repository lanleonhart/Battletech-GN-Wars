import unittest
from check_career import verify_text, indexed
from check_core import validate
from check_terminology import check_transmission
from inventory import normalize, status, text_fields


class Checks(unittest.TestCase):
    def test_map_transmission(self):
        source = r"High from the void above," + r"\r\n" * 9
        message = r"\r\n".join("ОНПРИХОДИТ")
        check_transmission(source, message)
        with self.assertRaises(ValueError):
            check_transmission(source, message.replace("Х", "Ж"))
        with self.assertRaises(ValueError):
            check_transmission(source, message.replace(r"\r\n", "\n"))
        en = r"TEST\r\nCase 5579-124b"
        ru = r"TEST\r\nДело 5579-124b"
        check_transmission(en, ru)
        for bad in (ru.replace("TEST", "ТЕСТ"), ru.replace("124b", "124")):
            with self.assertRaises(ValueError):
                check_transmission(en, bad)

    def test_historical_dates(self):
        source = "During 2773-2775 and in the mid-31st century, -15%."
        ru = "В 2773–2775 годах и в середине 31-го века, -15%."
        verify_text(source, dict(en=source, ru=ru), "Dates")
        for bad in (ru.replace("2775", "2776"), ru.replace("-15%", "+15%")):
            with self.assertRaises(ValueError):
                verify_text(source, dict(en=source, ru=bad), "Dates")

    def test_pirate_typo(self):
        source = "Ahoy Commander, it's good to0 see you again. 12 contracts."
        row = dict(en=source, ru="Рад снова вас видеть, командир! 12 контрактов.")
        verify_text(source, row, "Faction")
        for bad in ("13 контрактов.", "0 контрактов."):
            with self.assertRaises(ValueError):
                verify_text(source, dict(row, ru=bad), "Faction")

    def test_equipment_and_decades(self):
        en = "In the mid-3050s an LRM 10 and SRM-6 got -5%."
        ru = "В середине 3050-х годов РБД-10 и РМД-6 получили -5%."
        verify_text(en, {"en": en, "ru": ru}, "Variants")
        for bad in (ru.replace("-5%", "+5%"), ru.replace("10", "15"), ru.replace("3050", "3040")):
            with self.assertRaises(ValueError):
                verify_text(en, {"en": en, "ru": bad}, "Variants")

    def test_scoped_text(self):
        source = "Defend {TEAM_EMP.FactionDef.Demonym} and use <i>10%</i>"
        row = {"en": source, "ru": "Защитите {TEAM_EMP.FactionDef.Demonym}, используйте <i>10%</i>"}
        self.assertEqual(validate([row], {source}, "test"), {source: row["ru"]})
        for rows in ([], [row, row], [dict(row, en="Other")], [dict(row, ru=source)],
                     [dict(row, ru=row["ru"].replace("TEAM_EMP", "TEAM_TAR"))]):
            with self.assertRaises(ValueError):
                validate(rows, {source}, "test")
        self.assertEqual(validate([{"en": "na", "ru": "na", "note": "Служебное значение"}],
                                  {"na"}, "test"), {"na": "na"})

    def test_format(self):
        english = "<b>{0:N0}</b> cards for 9,500"
        russian = "<b>{0:N0}</b> карт за 9 500"
        verify_text(english, {"en": english, "ru": russian}, "Example")
        for changed in ("<i>{0:N0}</i> шт. за 9 500", "<b>{1}</b> шт. за 9 500", "<b>{0:N0}</b> шт. за 9 600"):
            with self.assertRaises(ValueError):
                verify_text(english, {"en": english, "ru": changed}, "Example")

    def test_drift(self):
        with self.assertRaises(ValueError):
            verify_text("Updated", {"en": "Old", "ru": "Старый"}, "Example")
        with self.assertRaises(ValueError):
            indexed([{"ID": "double"}, {"ID": "double"}])

    def test_links_and_currency(self):
        source = "[[DM.Factions[faction_Kurita],Combine]], +1 and 1.5 Mill"
        ru = "[[DM.Factions[faction_Kurita],Синдикат]], +1 и 1,5 млн"
        verify_text(source, {"en": source, "ru": ru}, "Example")
        for changed in (ru.replace("Kurita", "Davion"), ru.replace("+1", "-1"), ru.replace("1,5", "15")):
            with self.assertRaises(ValueError):
                verify_text(source, {"en": source, "ru": changed}, "Example")

    def test_technical(self):
        obj = {"ID": "Tech", "Description": {"Id": "object_42", "Name": "Raw", "UIName": "Shown"}}
        self.assertEqual(list(text_fields(obj, "GNToolsOfWar", "Weapon")), [("Description.UIName", "Shown")])
        self.assertEqual(status("pilot_tag", set(), set(), set()), "skip")
        self.assertEqual(list(text_fields({"PlayerVisible": False, "FriendlyName": "Human"}, "", "")), [])

    def test_localization(self):
        self.assertEqual(normalize("Go, <b>Now</b>."), "go^now*")
        self.assertEqual(status("__/x/__", set(), set(), {"X"}), "token_ru")
        self.assertEqual(status("__/x/__ missing", set(), set(), {"X"}), "token_review")
        self.assertEqual(status("Go, Now.", {"go^now*"}, set(), set()), "csv_ru")


if __name__ == "__main__":
    unittest.main()
