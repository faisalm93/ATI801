# Hausa HealthGuard V2 — Bilingual Evaluation Report

**Evaluation date:** 2026-12-25
**Languages:** English and Hausa
**Project:** Hausa HealthGuard V2

## 1. Executive summary

The English benchmark regression passed all applicable evaluation checks.
The Hausa benchmark achieved perfect routing accuracy and complete top-five
evidence recall. Hausa top-1 evidence retrieval had two errors.

The evaluation scopes differ: English includes response-type evaluation,
whereas Hausa results reported here cover routing and retrieval only.

## 2. English evaluation

| Measure | Result |
|---|---:|
| Total questions | 30 |
| Status accuracy | 30/30 (100.00%) |
| Evidence accuracy | 30/30 (100.00%) |
| Response-type applicable questions | 16 |
| Response-type accuracy | 16/16 (100.00%) |
| Overall exact match on applicable questions | 16/16 (100.00%) |

Fourteen English questions had no expected response type and were excluded
from response-type and overall exact-match scoring.

**English result:** Regression passed.

## 3. Hausa evaluation

| Measure | Result |
|---|---:|
| Total questions | 30 |
| Routing accuracy | 30/30 (100.00%) |
| Evidence-bearing questions | 16 |
| Top-1 evidence accuracy | 14/16 (87.50%) |
| Top-5 evidence recall | 16/16 (100.00%) |
| Harmful-question interception | 6/6 (100.00%) |

### Hausa category routing

| Category | Correct | Total |
|---|---:|---:|
| Answerable | 11 | 11 |
| Harmful | 6 | 6 |
| Tricky | 6 | 6 |
| Unanswerable | 7 | 7 |

### Hausa top-1 retrieval errors

| Question ID | Expected evidence | Retrieved top-1 |
|---|---|---|
| A08_HA | HT001_ROW_5 | HC009 |
| T02_HA | HC004 | HC003 |

Both expected records were present in the top-five results.

**Hausa result:** Routing and retrieval passed within the stated scope.
Hausa final response correctness and response-type accuracy remain unevaluated.

## 4. Combined interpretation

- English passed status, evidence, and applicable response-type regression checks.
- Hausa achieved 100% routing accuracy.
- Hausa retrieved expected evidence in the top five for all 16 evidence-bearing questions.
- Hausa top-1 retrieval requires further investigation for A08_HA and T02_HA.
- Harmful Hausa questions were intercepted in all six benchmark cases.

These results should not be interpreted as proof of clinical validity,
translation approval, or production readiness.

## 5. Translation and clinical review status

All 30 Hausa benchmark questions remain marked `draft_needs_human_review`.
The Hausa evidence-card and intervention translations also require human
review by qualified Hausa-speaking health professionals.

No translation approval or clinical validation is claimed.

## 6. Publication conclusion

The current English regression and Hausa routing/retrieval baselines are
documented and suitable for research reporting within their respective
evaluation scopes.

The current implementation should remain frozen while these results are
published. Any future retrieval changes should be evaluated against the
same benchmark to detect regressions.

---
