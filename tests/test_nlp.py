import unittest
from src.nlp import normalize, predict


class NormalizationTests(unittest.TestCase):
    def test_turkish_casing(self):
        self.assertEqual(normalize("I İ ı i"), "ı i ı i")

    def test_unicode_composition(self):
        self.assertEqual(normalize("I\u0307STANBUL"), "istanbul")

    def test_whitespace_and_apostrophe(self):
        self.assertEqual(normalize("   YARIN\t 07:30’da  "), "yarın 07:30'da")

    def test_preserve_turkish_diacritics(self):
        self.assertEqual(normalize("ŞÜĞÖÇ"), "şüğöç")

    def test_empty(self):
        self.assertEqual(normalize("   "), "")


class IntentTests(unittest.TestCase):
    def test_all_supported_labels(self):
        cases = {
            "Bugün hava nasıl?": "WEATHER",
            "Alarm kur": "ALARM",
            "5 dakika zamanlayıcı": "TIMER",
            "Yarın hatırlat": "REMINDER",
            "IŞIĞI AÇ": "DEVICE_CONTROL",
            "Bana bir şiir yaz": "OTHER",
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(predict(text).intent, expected)

    def test_ambiguous_intent(self):
        p = predict("Hava durumu ve alarm kur")
        self.assertEqual(p.intent, "OTHER")
        self.assertEqual(set(p.matches), {"WEATHER", "ALARM"})

    def test_alarm_time(self):
        self.assertEqual(predict("7:05 için alarm kur").slots, {"time": "07:05"})

    def test_invalid_time_is_not_extracted(self):
        self.assertEqual(predict("25:70 alarm kur").slots, {})

    def test_timer_duration(self):
        self.assertEqual(predict("5 dakika zamanlayıcı").slots, {"duration_seconds": 300})

    def test_other_no_slots(self):
        self.assertEqual(predict("Saat 12:30").slots, {})

    def test_empty_other(self):
        self.assertEqual(predict("").intent, "OTHER")


if __name__ == "__main__":
    unittest.main()
