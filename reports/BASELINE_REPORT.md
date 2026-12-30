# Observed baseline evaluation — 28 December 2026

Python 3.12.16; standard-library implementation; 24 unit tests passed.
Development/test split check: 36 development utterances, 60 test utterances,
no exact normalized text or ID overlap.

| Measure | Observed result |
|---|---:|
| Test utterances | 60 |
| Correct classifications | 49 |
| Incorrect classifications | 11 |
| Accuracy | 81.67% |
| Macro F1 | 83.73% |

Per-class F1: WEATHER 88.89%, ALARM 84.21%, TIMER 88.89%, REMINDER 94.12%,
DEVICE_CONTROL 84.21%, OTHER 62.07%. See metrics.json for exact values and
confusion matrix. All results are computed from the included AI-drafted sample,
not a real-world benchmark, and personal human annotation is still pending.

Examples of actual errors:
- "Dışarı çıkarken şemsiye almalı mıyım?" expected WEATHER, predicted OTHER:
  implicit weather intent is not covered by the explicit patterns.
- "Çalar saati yediye ayarla" expected ALARM, predicted OTHER:
  synonym and spelled-out time are not covered.
- "Işık hızını açıklar mısın?" expected OTHER, predicted DEVICE_CONTROL:
  overly broad matching of the device word and the prefix of "açıklar".
- "Alarm nedir, kelime anlamı?" expected OTHER, predicted ALARM:
  lexical matching does not distinguish metalinguistic questions.

The rubric was clarified for the originally ambiguous test-040 label before
the final reported run; see docs/DATA_CARD.md. No rules were changed after
the initial measurement. LLM comparison is not yet run.
