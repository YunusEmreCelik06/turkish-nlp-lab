# Dataset and evaluation statement

- Purpose: small educational Turkish assistant intent-classification demonstration.
- Origin: all 96 seed utterances and provisional labels were drafted by ChatGPT for
  this project. They are synthetic, fictional, and contain no collected user messages.
  They are not Samsung data and do not represent real users or natural utterance frequencies.
- Development: 36 examples, 6 per label. Test: 60 examples, with 9 REMINDER and
  11 OTHER after one documented label correction; other classes have 10 each.
- Both splits and the rules were created during the same assisted development
  session. The test is a teaching sample, not a blinded or independent benchmark.
  No exact normalized duplicates exist between splits. Similar paraphrases and
  shared patterns may still occur, and coverage is limited.
- Annotation correction during initial review: test-040 ("Bunu daha sonra bana söyle")
  changed REMINDER -> OTHER because it lacks a task referent, consistent with the
  isolated-utterance rubric. Rules were unchanged. Initial draft result was 48/60;
  the regenerated report is the final seed-sample result.
- Human review and independently written Turkish evaluation data are pending.
- Metric: accuracy; macro-F1 over labels with reference support; per-label
  precision, recall and F1; confusion matrix. No confidence scores or statistical claims.
- The slot extraction is illustrative only and has unit tests; there is no
  annotated slot benchmark and no slot F1 claimed.
- The rule engine is not trained ML, a language model or a product assistant.
- LLM evaluation requires actual model output imported by the user. No LLM
  predictions/results are supplied or claimed; the unit-test fixture is fictional software test data.
