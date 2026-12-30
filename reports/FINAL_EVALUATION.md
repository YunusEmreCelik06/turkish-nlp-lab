# Final Evaluation Report

Date: 30 December 2026

- Rule-based baseline: 49/60 correct.
- GPT-6.2 Sol, ordered test: 59/60 correct.
- GPT-6.2 Sol, shuffled test: 60/60 correct.
- User-authored extended examples: 12/14 correct.
- Automated software tests: 24/24 passed.

## Error Analysis

The rule-based system did not recognize cellular-data and
vibration-mode requests in the expanded device-control scope.

In the first LLM test, the model classified an ambiguous
utterance as REMINDER rather than OTHER.

## Evaluation Limitations

The main dataset is synthetic and small. The shuffled test
uses the same 60 utterances, changing their order and IDs.
The user-written examples and AI-assisted labels are not
an independently annotated linguistic benchmark.

The model predictions were transferred from separate
ChatGPT conversations without changing their labels.
