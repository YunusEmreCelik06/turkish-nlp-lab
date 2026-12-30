# Turkish NLP Lab

An AI-assisted personal learning project focused on Turkish natural
language processing, intent classification and LLM evaluation.

## Features
- Turkish-aware Unicode and case normalization
- Regular expression based intent classification
- Time and duration extraction
- Turkish language data annotation
- Automated testing and error analysis
- Comparison of rule-based NLP and GPT-6.2 Sol

## Experimental Results

| Experiment | Correct | Accuracy | Macro F1 |
|---|---:|---:|---:|
| Rule-based baseline | 49/60 | 81.67% | 83.73% |
| GPT-6.2 Sol | 59/60 | 98.33% | 98.33% |
| GPT-6.2 Sol (shuffled test) | 60/60 | 100% | 100% |
| Extended user-authored examples (rule-based) | 12/14 | 85.71% | 80.95% |

All 24 automated software tests passed.

## Requirements

Python 3.10 or later. No external dependencies.

## Run locally

    python -m unittest discover -s tests -v
    python -m src.cli classify "Saat 07:30 icin alarm kur"
    python -m src.cli evaluate

## Limitations

The main dataset contains 96 AI-drafted synthetic utterances,
including 60 test examples. The shuffled experiment reuses the
same test examples and is not an independent benchmark.

The user contributed 14 additional Turkish examples, with
AI-assisted labeling and review. Two expanded device-control
examples were misclassified by the rule-based system.

The reported scores do not establish general Turkish NLP accuracy.

Development was AI-assisted. The user conducted local testing,
contributed language examples and performed the LLM evaluation.

## Author

Yunus Emre Celik
Software Development student, WSB Merito University.
