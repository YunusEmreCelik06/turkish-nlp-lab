# Turkish intent annotation guidelines

## Unit of annotation
One assistant utterance, one label. Classify the user's communicative purpose,
not just keywords. Do not execute requests. The task is limited to five supported
intent categories plus OTHER.

| Label | Definition | Example |
|---|---|---|
| WEATHER | Weather, temperature, forecast, rain, wind or an implied weather question | "Yarın şemsiye gerekli mi?" |
| ALARM | Manage a wake-up alarm or ask the assistant to wake the user | "Beni 06:30'da uyandır." |
| TIMER | Start, stop, change or query a countdown/elapsed-time tool | "Üç dakika geri say." |
| REMINDER | Ask for a reminder about a sufficiently specified task or event | "Akşam e-postayı göndermeyi hatırlat." |
| DEVICE_CONTROL | Adjust lights, volume, screen, Wi-Fi or Bluetooth | "Lambayı kapat." |
| OTHER | Unsupported topic, vague/context-dependent input, or multiple independent supported intents | "Bunu yap." |

**Boundary rules:**
- A question about the dictionary meaning of "alarm" is OTHER, not ALARM.
- A general science question involving light is OTHER, not DEVICE_CONTROL.
- Two independent supported actions in the same utterance are OTHER in this
  single-label task. This is a task-design decision, not a general linguistic fact.
- An indirect question can map to a supported category if the purpose is inferable
  without additional dialogue. "Bunu daha sonra bana söyle" lacks a referent in
  an isolated example, so classify it OTHER.
- A request to be notified about a task is REMINDER; a request for a countdown is TIMER.
- If unsure, record the reason in a separate annotation note instead of forcing
  certainty. Review ambiguous cases before freezing the reference labels.

## Human review
Create at least 12 original utterances, ideally two per label. Include natural
Turkish, informal phrasing, orthographic variation, implicit intent and at least
two negative/ambiguous cases. Do not copy the existing corpus or review model
predictions until your reference labels are fixed. Save the filled template as
data/human_test.csv. Record the date, annotator, disagreements/revisions and
reasons in a new docs/HUMAN_REVIEW.md. Never claim these labels are human-verified
until that work actually happens.
