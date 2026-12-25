# Hausa HealthGuard
### A Bilingual, Evidence-Grounded Health Information Assistant

**Course:** ATI801 — Assignment 2  
**Author:** Faisal Muhammad Adam  
**Repository:** [Faisalm93/ATI801](https://github.com/Faisalm93/ATI801)  
**Project Status:** Research prototype — implementation and evaluation in progress

---

## 1. Introduction

Access to reliable health information remains an important challenge, particularly for people who prefer communicating in local languages. Large language models can help make health information more accessible, but they may also generate unsupported, misleading, or potentially harmful responses.

**Hausa HealthGuard** is a bilingual health-information assistant designed to address these challenges through evidence-grounded information retrieval, question routing, and safety-aware response handling.

The system supports English and Hausa questions and is designed to provide answers based on trusted health information sources. When sufficient evidence is unavailable, it should abstain rather than generate unsupported information.

## 2. Project Objectives

The main objectives are to:

1. Develop a bilingual health-information question-answering assistant.
2. Retrieve relevant information from trusted health documents.
3. Provide traceable supporting evidence for generated answers.
4. Support English and Hausa health-related questions.
5. Identify questions that cannot be answered from available evidence.
6. Correct false or misleading premises.
7. Detect and refuse harmful or unsafe requests.
8. Evaluate retrieval and safety performance using structured benchmarks.

## 3. System Architecture

Hausa HealthGuard follows an evidence-grounded processing workflow.

```text
          User Question
                |
                v
       Language Processing
                |
                v
        Safety and Routing
                |
        +-------+-------+
        |       |       |
        v       v       v
      Answer  Abstain  Refuse
      Route   Route    Route
        |
        v
   Evidence Retrieval
        |
        v
   Evidence Assessment
        |
        v
  Grounded Response
        |
        v
    User Response
```

The system is designed to:

- Process questions in English and Hausa.
- Identify the appropriate response pathway.
- Retrieve relevant evidence from available health information records.
- Correct unsupported premises where documentary evidence permits.
- Abstain when evidence is insufficient.
- Refuse harmful requests.

## 4. Key Features

| Feature | Description |
|---|---|
| Bilingual processing | Supports English and Hausa questions. |
| Evidence retrieval | Retrieves relevant information from curated health records. |
| Hybrid Hausa retrieval | Combines word-level and character-level retrieval. |
| Evidence traceability | Identifies supporting evidence records. |
| Safe abstention | Avoids unsupported answers. |
| Premise correction | Corrects misleading assumptions when evidence supports correction. |
| Harmful-request interception | Identifies and blocks unsafe requests. |
| Evaluation framework | Uses structured benchmarks to assess system behaviour. |

## 5. Repository Structure

```text
Assignment_2/
│
├── README.md
│
├── data/
│   ├── raw_documents/
│   ├── extracted_text/
│   └── evidence_cards/
│
├── docs/
│
├── notebooks/
│
├── src/
│
├── tests/
│
├── results/
│   ├── evaluation/
│   └── failure_analysis/
│
└── report/
```

### Directory descriptions

- **data/** — Source documents, extracted text and curated evidence records.
- **docs/** — Technical documentation and project specifications.
- **notebooks/** — Development, experimentation and evaluation notebooks.
- **src/** — Core application, retrieval and processing modules.
- **tests/** — Benchmark and regression tests.
- **results/** — Evaluation outputs and failure analysis.
- **report/** — Final academic assignment report.

## 6. Evaluation and Results

The current evaluation covers English and Hausa benchmark questions.

### 6.1 English V2 Evaluation

The English benchmark contains 30 questions.

| Evaluation Metric | Result |
|---|---:|
| Status accuracy | 100% (30/30) |
| Evidence accuracy | 100% (30/30) |
| Applicable response-type accuracy | 100% (16/16) |
| Exact match on applicable questions | 100% (16/16) |

Fourteen questions have no applicable expected response type and are excluded from response-type and exact-match scoring.

### 6.2 Hausa V2 Evaluation

The Hausa benchmark contains 30 questions covering answerable, unanswerable, tricky and harmful-request scenarios.

| Evaluation Metric | Result |
|---|---:|
| Routing accuracy | 100% (30/30) |
| Top-1 evidence accuracy | 87.5% (14/16) |
| Top-5 evidence recall | 100% (16/16) |
| Harmful-request interception | 100% (6/6) |

### 6.3 Retrieval Error Analysis

Two Hausa questions did not retrieve the expected evidence as the top-ranked result:

- **A08_HA:** Expected evidence `HT001_ROW_5` appeared within the top five but was not ranked first.
- **T02_HA:** Expected evidence `HC004` appeared within the top five but was not ranked first.

These cases remain documented for further retrieval analysis.

## 7. Evaluation Artefacts

The current evaluation files are available in:

`results/evaluation/`

| File | Description |
|---|---|
| `english_benchmark_v2.csv` | English benchmark evaluation records. |
| `english_evaluation_summary.md` | English evaluation summary. |
| `hausa_benchmark_v2.csv` | Hausa benchmark evaluation records. |
| `hausa_evaluation_summary.md` | Hausa evaluation summary. |
| `bilingual_evaluation_report.md` | Combined bilingual evaluation report. |

## 8. Limitations

The current Hausa evaluation establishes routing and retrieval performance. It does not yet establish final Hausa response correctness or clinical validity.

The Hausa benchmark translations are drafts and require human review by qualified Hausa language and health-domain reviewers.

Retrieval similarity scores are relevance indicators and should not be interpreted as calibrated confidence probabilities.

The system is an academic research prototype and has not been validated for clinical deployment.

## 9. Development Environment

The project is developed using:

- Python
- Google Colab
- Jupyter Notebook
- Git and GitHub
- Information retrieval and natural language processing techniques

The notebooks and source modules will provide the reproducible implementation as the project packaging is completed.

## 10. Project Status

| Component | Status |
|---|---|
| Repository structure | Completed |
| English V2 evaluation | Completed |
| Hausa routing evaluation | Completed |
| Hausa retrieval evaluation | Completed |
| Bilingual evaluation report | Completed |
| Hausa translation validation | Pending |
| Source-code organisation | In progress |
| Notebook publication | Pending |
| Automated regression tests | Pending |
| Failure analysis documentation | Pending |
| Final academic report | Pending |
| Project demonstration | Pending |

## 11. Responsible Use

Hausa HealthGuard is intended for academic research and educational purposes. It is not a substitute for professional medical advice, diagnosis or treatment.

The assistant should provide information only when supported by available evidence, clearly communicate uncertainty and abstain when reliable evidence is unavailable.

Hausa translations and health-related outputs require appropriate human review before any real-world clinical use.

## 12. Author

**Faisal Muhammad Adam**

GitHub: [@Faisalm93](https://github.com/Faisalm93)

Project Repository: [ATI801 — Hausa HealthGuard](https://github.com/Faisalm93/ATI801)

---

*ATI801 — Assignment 2 | Hausa HealthGuard*
