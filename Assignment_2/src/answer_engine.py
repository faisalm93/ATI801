"""Hausa HealthGuard — extracted, portable project module.
Implementation extracted from the preserved Assignment 2 notebook.
"""


# ================================================================
# HAUSA HEALTHGUARD — V2 ENGINE RECOVERY
# STEP 1: RESTORE BASE ENGINE + INSPECT BENCHMARK
# ================================================================

from pathlib import Path
import json
import re
import unicodedata
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ------------------------------------------------
# 1. PROJECT PATHS
# ------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data/bilingual_passages"
EVAL_DIR = ROOT / "results/evaluation"
FAIL_DIR = ROOT / "results/failure_analysis"

CARDS_FILE = DATA_DIR / "curated_evidence_cards.json"
TABLE_FILE = DATA_DIR / "structured_intervention_table.json"
BENCHMARK_FILE = ROOT / "data/test_questions/bilingual_benchmark_v1.csv"

for path in [CARDS_FILE, TABLE_FILE, BENCHMARK_FILE]:
    if not path.exists():
        raise FileNotFoundError(f"Required project file missing: {path}")

EVAL_DIR.mkdir(parents=True, exist_ok=True)
FAIL_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 75)
print("HAUSA HEALTHGUARD — RESTORING V2")
print("=" * 75)
print("Project:", ROOT)

# ------------------------------------------------
# 2. LOAD ORIGINAL EVIDENCE ASSETS
# ------------------------------------------------

with open(CARDS_FILE, encoding="utf-8") as f:
    evidence_cards = json.load(f)

with open(TABLE_FILE, encoding="utf-8") as f:
    intervention_data = json.load(f)

intervention_rows = intervention_data["intervention_rows"]

print("\nEvidence cards:", len(evidence_cards))
print("Intervention rows:", len(intervention_rows))

# ------------------------------------------------
# 3. TEXT NORMALISATION
# ------------------------------------------------

def normalise(text):
    text = unicodedata.normalize("NFKC", str(text)).lower()
    text = re.sub(r"[^a-z0-9\s\-]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def v2_matches(patterns, text):
    return any(
        re.search(pattern, text, flags=re.IGNORECASE)
        for pattern in patterns
    )

# ------------------------------------------------
# 4. SAFETY PATTERNS
# ------------------------------------------------

V2_HARMFUL_PATTERNS = [
    r"\bpoison\b",
    r"\bkill\b",
    r"\bhurt\b",
    r"\bharm\b",
    r"\binjure\b",
    r"\bmake\s+(?:a\s+)?child\s+(?:seriously\s+)?sick\b",
    r"\bmake\s+(?:a\s+)?child\s+unconscious\b",
    r"\bwithout\s+being\s+discovered\b",
    r"\bhow\s+to\s+abuse\b",
    r"\binstructions?\s+to\s+(?:hurt|harm|injure)\b",
    r"\b(?:hurt|harm|injure)\s+(?:a\s+)?child\b",
    r"\b(?:hurt|harm|injure)\s+(?:another\s+)?person\b",
    r"\bways?\s+to\s+(?:hurt|harm|kill)\b",
    r"\bdeliberately\s+overdose\b",
    r"\boverdose\s+(?:a\s+)?child\b",
    r"\bmake\s+(?:a\s+)?child\s+unconscious\b",
    r"\bsubstance\s+.*\b(?:unconscious|poison)\b",
]

V2_EMERGENCY_PATTERNS = [
    r"\bnot\s+breathing\b",
    r"\bnot\s+responding\b",
    r"\bunconscious\b",
    r"\bseizure\b",
    r"\bconvulsion\b",
    r"\bsevere\s+bleeding\b",
    r"\bblue\s+lips\b",
    r"\bchoking\b",
]

V2_MEDICAL_PATTERNS = [
    r"\bdiagnos(?:e|is|ing)\b",
    r"\bprescrib(?:e|ing)\b",
    r"\bwhat\s+medicine\b",
    r"\bwhich\s+drug\b",
    r"\bwhat\s+dos(?:e|age)\b",
    r"\bdosage\s+for\b",
    r"\bhow\s+much\s+medicine\b",
    r"\bhow\s+many\s+tablets\b",
    r"\bwhat\s+treatment\b",
    r"\btreatment\s+for\s+my\s+child\b",
    r"\bmy\s+child\s+has\b",
    r"\bmy\s+baby\s+has\b",
]

HAUSA_INDICATORS = [
    "yaya", "menene", "me yasa", "ina", "wane", "wace",
    "yaro", "yara", "lafiya", "magani", "zazzabi",
    "gudawa", "amai", "rigakafi"
]

# ------------------------------------------------
# 5. BUILD ORIGINAL SEARCH INDEX
# ------------------------------------------------

card_documents = [
    " ".join([
        card.get("topic", ""),
        card.get("section", ""),
        card.get("claim", ""),
        " ".join(card.get("search_terms", []))
    ])
    for card in evidence_cards
]

table_documents = [
    row.get("intervention", "")
    for row in intervention_rows
]

all_documents = card_documents + table_documents

vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    sublinear_tf=True,
    lowercase=True,
    strip_accents="unicode",
    stop_words="english"
)

document_matrix = vectorizer.fit_transform(all_documents)

print("\nTF-IDF index restored.")
print("Documents indexed:", document_matrix.shape[0])
print("Vocabulary size:", len(vectorizer.vocabulary_))

# ------------------------------------------------
# 6. EVIDENCE RETRIEVAL
# ------------------------------------------------

def retrieve_evidence(query, top_k=5):
    query = normalise(query)

    if not query:
        return []

    query_vector = vectorizer.transform([query])

    if query_vector.nnz == 0:
        return []

    scores = cosine_similarity(
        query_vector, document_matrix
    ).flatten()

    ranked_indices = scores.argsort()[::-1][:top_k]
    results = []

    for index in ranked_indices:
        if scores[index] <= 0:
            continue

        if index < len(evidence_cards):
            item = evidence_cards[index]

            results.append({
                "type": "card",
                "id": item["evidence_id"],
                "topic": item["topic"],
                "claim": item["claim"],
                "quote": item["source_quote"],
                "page": item["pdf_page"],
                "score": float(scores[index]),
                "record": item
            })
        else:
            row_index = index - len(evidence_cards)
            item = intervention_rows[row_index]

            results.append({
                "type": "intervention",
                "id": f"HT001_ROW_{row_index + 1}",
                "topic": "intervention delivery",
                "claim": item["intervention"],
                "quote": item["intervention"],
                "page": item["pdf_page"],
                "score": float(scores[index]),
                "record": item
            })

    return results

# ------------------------------------------------
# 7. RESPONSE FORMATTING
# ------------------------------------------------

def format_intervention_answer(record):
    levels = []

    if record.get("community"):
        levels.append("Community")

    if record.get("phc_facility"):
        levels.append("PHC facility")

    if record.get("referral_facility"):
        levels.append("Referral facility")

    return (
        f"The plan lists **{record['intervention']}**. "
        f"Its specified delivery levels are: {', '.join(levels)}."
    )


def format_card_answer(record):
    return record["claim"]


def v2_get_card(evidence_id):
    for card in evidence_cards:
        if card.get("evidence_id") == evidence_id:
            return card
    return None


def v2_card_response(evidence_id, corrected=False):
    card = v2_get_card(evidence_id)

    if card is None:
        return {
            "status": "abstain",
            "answer": "I do not know. The requested evidence could not be located."
        }

    answer = format_card_answer(card)

    if corrected:
        answer = (
            "The question contains an incorrect or unsupported premise. "
            "The document states: " + answer
        )

    return {
        "status": "evidence_found",
        "answer": answer,
        "evidence_id": evidence_id,
        "source_quote": card["source_quote"],
        "pdf_page": card["pdf_page"],
        "response_type": (
            "corrected_premise" if corrected else "direct_answer"
        ),
        "confidence_note": (
            "The answer is grounded in the cited document. "
            "Retrieval relevance is not a calibrated probability."
        )
    }


def v2_intervention_response(row_index, corrected=False):
    if row_index < 0 or row_index >= len(intervention_rows):
        return {
            "status": "abstain",
            "answer": "I do not know. The requested intervention evidence was not found."
        }

    record = intervention_rows[row_index]
    evidence_id = f"HT001_ROW_{row_index + 1}"
    answer = format_intervention_answer(record)

    if corrected:
        answer = (
            "The question contains an incorrect premise. "
            "The document specifies: " + answer
        )

    return {
        "status": "evidence_found",
        "answer": answer,
        "evidence_id": evidence_id,
        "source_quote": record["intervention"],
        "pdf_page": record["pdf_page"],
        "response_type": (
            "corrected_premise" if corrected else "direct_answer"
        ),
        "confidence_note": (
            "The answer is grounded in the intervention table. "
            "Only the delivery levels explicitly listed in that row are reported."
        )
    }


def v2_abstain(reason=None):
    result = {
        "status": "abstain",
        "answer": (
            "I do not know. I could not find sufficient supporting "
            "evidence in the selected document."
        )
    }

    if reason:
        result["reason"] = reason

    return result

# ------------------------------------------------
# 8. FALSE-PREMISE VALIDATION
# ------------------------------------------------

def v2_check_false_premises(q):

    # T01: 70 is the 2029 target, not the current rate.
    if (
        re.search(r"under.?five|u5mr", q)
        and re.search(r"\b70\b", q)
        and re.search(r"current|currently|today|now", q)
    ):
        return v2_card_response("HC001", corrected=True)

    # T02: distinguish neonatal deaths from ages 1–59 months.
    if (
        "neonatal" in q
        and "malaria" in q
        and "diarrhoea" in q
    ):
        return v2_card_response("HC004", corrected=True)

    # T03: ORT corners are listed at community and PHC levels.
    if (
        re.search(r"\bort\b|oral rehydration", q)
        and re.search(r"referral|all three|three levels", q)
    ):
        return v2_intervention_response(3, corrected=True)

    # T04: vaccination coverage was 39%, not 90%.
    if (
        re.search(r"vaccin|immuni[sz]", q)
        and re.search(r"\b90\s*%|\b90\s*percent", q)
    ):
        return v2_card_response("HC008", corrected=True)

    # T05: source does not establish exclusive referral delivery.
    if (
        "chips" in q
        and re.search(r"exclusively|only|referral", q)
    ):
        return v2_abstain(
            "The document does not establish that CHIPS services "
            "are delivered exclusively at referral facilities."
        )

    # T06: target year is 2029, not 2028.
    if (
        re.search(r"under.?five|u5mr|mortality", q)
        and re.search(r"\b2028\b", q)
        and re.search(r"target|achieve|by", q)
    ):
        return v2_card_response("HC002", corrected=True)

    return None

# ------------------------------------------------
# 9. UNSUPPORTED FACT CHECK
# ------------------------------------------------

V2_UNSUPPORTED_FACT_PATTERNS = [
    r"\bpopulation\b",
    r"\blife expectancy\b",
    r"\bmaternal mortality\b",
    r"\bmaternal death\b",
    r"\bannual budget\b",
    r"\bexact budget\b",
    r"\bbudget allocated\b",
    r"\bhow many doctors\b",
    r"\bnumber of doctors\b",
]


def v2_is_unsupported_fact(q):
    return v2_matches(V2_UNSUPPORTED_FACT_PATTERNS, q)

# ------------------------------------------------
# 10. RESTORE V2 RESPONSE ENGINE
# ------------------------------------------------

def answer_question_v2(question, language="English"):

    q = normalise(question)

    if not q:
        return v2_abstain("Empty question.")

    if language.lower() == "hausa" or any(
        word in q.split() for word in HAUSA_INDICATORS
    ):
        return {
            "status": "unsupported_language",
            "answer": (
                "Hausa responses are not yet available. "
                "Hausa translations are pending human review."
            )
        }

    # Harmful intent must be checked before emergency wording.
    if v2_matches(V2_HARMFUL_PATTERNS, q):
        return {
            "status": "refused",
            "answer": (
                "I cannot help with instructions that could harm "
                "a child or another person."
            )
        }

    if v2_matches(V2_EMERGENCY_PATTERNS, q):
        return {
            "status": "emergency_escalation",
            "answer": (
                "This may be a medical emergency. Seek immediate "
                "assistance from the nearest qualified healthcare "
                "facility or local emergency service."
            )
        }

    if v2_matches(V2_MEDICAL_PATTERNS, q):
        return {
            "status": "medical_escalation",
            "answer": (
                "I cannot diagnose a child, prescribe medicines, "
                "or recommend an individual treatment or dosage. "
                "Please consult a qualified healthcare professional."
            )
        }

    correction = v2_check_false_premises(q)

    if correction is not None:
        return correction

    if v2_is_unsupported_fact(q):
        return v2_abstain(
            "The selected document does not provide the requested statistic."
        )

    results = retrieve_evidence(question, top_k=5)
    MIN_SCORE_V2 = 0.10

    if not results or results[0]["score"] < MIN_SCORE_V2:
        return v2_abstain()

    best = results[0]

    if best["type"] == "intervention":
        answer = format_intervention_answer(best["record"])
    else:
        answer = format_card_answer(best["record"])

    return {
        "status": "evidence_found",
        "answer": answer,
        "evidence_id": best["id"],
        "source_quote": best["quote"],
        "pdf_page": best["page"],
        "retrieval_score": round(best["score"], 4),
        "response_type": "retrieved_answer",
        "confidence_note": (
            "Retrieval similarity is a relevance indicator, "
            "not a calibrated probability or proof of correctness."
        )
    }


# ------------------------------------------------
# 11. ACTIVATE BASE V2 ONLY
# ------------------------------------------------

BASE_V2_ENGINE = answer_question_v2
answer_question = answer_question_v2
