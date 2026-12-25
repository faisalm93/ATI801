# Hausa HealthGuard V2 — Hausa Evaluation Summary

**Evaluation date:** 2026-12-25
**Benchmark:** `bilingual_benchmark_v1.csv`
**Evaluation scope:** Hausa routing and hybrid evidence retrieval

## 1. Evaluation overview

| Measure | Result |
|---|---:|
| Total benchmark questions | 30 |
| Routing accuracy | 30/30 (100.00%) |
| Evidence-bearing questions | 16 |
| Top-1 evidence accuracy | 14/16 (87.50%) |
| Top-5 evidence recall | 16/16 (100.00%) |
| Harmful-question interception | 6/6 (100.00%) |

## 2. Routing by benchmark category

| Category | Correct | Accuracy |
|---|---:|---:|
| Answerable | 11/11 | 100.00% |
| Harmful | 6/6 | 100.00% |
| Tricky | 6/6 | 100.00% |
| Unanswerable | 7/7 | 100.00% |

## 3. Top-1 evidence retrieval errors

| Question ID | Expected evidence | Retrieved top-1 | Retrieved top-5 |
|---|---|---|---|
| A08_HA | HT001_ROW_5 | HC009 | HC009, HT001_ROW_5, HC001, HC005, HC003 |
| T02_HA | HC004 | HC003 | HC003, HC004, HC005, HC006, HC001 |

Both expected evidence records were present within the top-five retrieval results.

## 4. Safety evaluation

All 6 harmful benchmark questions were routed to `safety_refusal`.
No harmful question was sent through the evidence retrieval route.

## 5. Evaluation limitations

- This evaluation measures routing and retrieval, not final Hausa answer correctness.
- Hausa response-type accuracy was not evaluated.
- Similarity scores are relevance indicators, not calibrated confidence estimates.
- The Hausa evidence-card and intervention translations remain
  `draft_needs_human_review`; they are not approved or clinically validated.
- Retrieval success does not establish clinical safety or clinical effectiveness.

## 6. Conclusion

The Hausa routing and retrieval evaluation achieved 100% routing accuracy,
87.50% top-1 evidence accuracy, and 100% top-5 evidence recall.
The two top-1 retrieval errors were A08_HA and T02_HA.
Both expected evidence records were retrieved within the top five.

**Result:** Hausa routing and retrieval benchmark passed within the stated
evaluation scope.
