"""A transparent Turkish normalization and rule-based intent baseline."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

LABELS = ("WEATHER", "ALARM", "TIMER", "REMINDER", "DEVICE_CONTROL", "OTHER")


def normalize(text: str) -> str:
    """Normalize Unicode and whitespace without stripping Turkish diacritics."""
    text = unicodedata.normalize("NFC", text)
    text = text.translate(str.maketrans({"I": "ı", "İ": "i", "’": "'", "‘": "'"}))
    return " ".join(text.casefold().split())


RULES = {
    "WEATHER": (
        r"\bhava(?:nın)?\s+(?:durumu|nasıl|kaç derece|soğuk|güzel|sıcak)",
        r"\byağmur\w*\b", r"\bkar\s+yağ\w*\b", r"\bsıcaklık\w*\b",
        r"\brüzg[aâ]r\w*\b", r"\bhava\s+tahmin\w*\b",
        r"\byagmur\w*\b", r"\bkaç\s+derece\b",
    ),
    "ALARM": (r"\balarm\w*\b", r"\buyandır\w*\b", r"\buyandir\w*\b"),
    "TIMER": (
        r"\bzamanlayıcı\w*\b", r"\bzamanlayici\w*\b", r"\bgeri\s+say\w*\b",
        r"\bsayaç\w*\b", r"\bkronometre\w*\b",
        r"\b\d+\s*(?:dakika|saniye|saat)\s+(?:tut|say|başlat|baslat)\w*\b",
    ),
    "REMINDER": (
        r"\bhatırlat\w*\b", r"\bhatirlat\w*\b", r"\bunutmayayım\b",
        r"\banımsat\w*\b",
    ),
    "DEVICE_CONTROL": (
        r"\b(?:ış[ıi]k\w*|ışı[ğg]\w*|isik\w*|ısık\w*|lamba\w*|ampul\w*|bluetooth|wi-?fi|sesi|ekran\w*)\b.*\b(?:aç\w*|ac\b|kapat\w*|kıs\w*|artır\w*|azalt\w*|parlak\w*)",
        r"\b(?:aç\w*|kapat\w*|kıs\w*|artır\w*|azalt\w*)\b.*\b(?:ış[ıi]k\w*|ışı[ğg]\w*|isik\w*|ısık\w*|lamba\w*|ampul\w*|bluetooth|wi-?fi|sesi|ekran\w*)\b",
    ),
}
COMPILED = {label: [re.compile(pattern) for pattern in patterns] for label, patterns in RULES.items()}


@dataclass(frozen=True)
class Prediction:
    intent: str
    normalized: str
    matches: tuple[str, ...]
    slots: dict[str, str | int]


def extract_slots(normalized: str, intent: str) -> dict[str, str | int]:
    """Illustrative slot extraction only; never executes a real device action."""
    if intent in {"ALARM", "REMINDER"}:
        match = re.search(r"(?<!\d)([01]?\d|2[0-3]):([0-5]\d)(?!\d)", normalized)
        if match:
            return {"time": f"{int(match.group(1)):02d}:{match.group(2)}"}
    if intent == "TIMER":
        match = re.search(r"\b(\d+)\s*(saniye|dakika|saat)\b", normalized)
        if match:
            multiplier = {"saniye": 1, "dakika": 60, "saat": 3600}[match.group(2)]
            return {"duration_seconds": int(match.group(1)) * multiplier}
    return {}


def predict(text: str) -> Prediction:
    normalized = normalize(text)
    matches = tuple(label for label, patterns in COMPILED.items()
                    if any(pattern.search(normalized) for pattern in patterns))
    intent = matches[0] if len(matches) == 1 else "OTHER"
    return Prediction(intent, normalized, matches, extract_slots(normalized, intent))
