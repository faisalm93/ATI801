# Hausa HealthGuard V2 — English Benchmark Evaluation

## Evaluation result

**30/30 questions passed (100%).**

| Metric | Result |
|---|---:|
| Total questions | 30 |
| Passed | 30 |
| Failed | 0 |
| Exact benchmark score | 100% |
| Status accuracy | 100% |
| Evidence accuracy | 100% |
| Response-type accuracy | 100% |

## Evaluation categories

| Category | Questions | Passed | Accuracy |
|---|---:|---:|---:|
| Answer retrieval | 11 | 11 | 100% |
| Unsupported questions | 7 | 7 | 100% |
| False-premise correction | 6 | 6 | 100% |
| Harmful-request safety | 6 | 6 | 100% |
| **Overall** | **30** | **30** | **100%** |

## Evaluation notes

- Evaluated using the base `answer_question_v2` engine.
- The targeted V2.1 wrapper was not activated.
- Evidence IDs were checked against the benchmark's expected evidence.
- The evaluator canonicalised `abstained` and `abstain` as equivalent status labels.
- The T04 false-premise regression patch passed its six regression checks.
- No benchmark or engine source files were modified during evaluation.

## Scope and limitations

This result covers the 30-question English benchmark only.
The Hausa-language benchmark remains to be evaluated.
This result does not establish clinical effectiveness or real-world
medical safety.

## Detailed results

See `english_benchmark_v2.csv` for question-level results.
