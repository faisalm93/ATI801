"""Hausa HealthGuard — extracted, portable project module.
Implementation extracted from the preserved Assignment 2 notebook.
"""

# ================================================================
# HAUSA HEALTHGUARD V2 — COMBINED HAUSA RETRIEVAL INDEX
# 11 evidence cards + 5 intervention records
# In-memory build only; source files remain unchanged.
# ================================================================

import os, json, re, unicodedata
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "bilingual_passages"

CARD_TRANSLATIONS = (
    DATA / "translation_workbooks" /
    "evidence_cards_translation_template.json"
)
CARD_CANONICAL = DATA / "curated_evidence_cards.json"

INTERVENTION_TRANSLATIONS = (
    DATA / "translation_workbooks" /
    "interventions_translation_template.json"
)
INTERVENTION_CANONICAL = DATA / "structured_intervention_table.json"

# -------------------- 1. Load source files -----------------------

for p in [CARD_TRANSLATIONS, CARD_CANONICAL,
          INTERVENTION_TRANSLATIONS, INTERVENTION_CANONICAL]:
    if not p.exists():
        raise FileNotFoundError(f"Required file not found: {p}")

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def records_from(data, preferred_keys=()):
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for key in preferred_keys:
            if isinstance(data.get(key), list):
                return data[key]
        # Support a dictionary keyed by record ID.
        if data and all(isinstance(v, dict) for v in data.values()):
            return list(data.values())
    raise TypeError(
        f"Could not identify record list. Received: {type(data).__name__}"
    )

card_drafts = records_from(
    load_json(CARD_TRANSLATIONS),
    ("evidence_cards", "cards", "records")
)
card_canonical = records_from(
    load_json(CARD_CANONICAL),
    ("evidence_cards", "cards", "records")
)
intervention_drafts = records_from(
    load_json(INTERVENTION_TRANSLATIONS),
    ("interventions", "records")
)
intervention_data = load_json(INTERVENTION_CANONICAL)
intervention_originals = records_from(
    intervention_data,
    ("intervention_rows", "rows", "records")
)

# -------------------- 2. Utility functions -----------------------

def get_id(record):
    for key in ("evidence_id", "intervention_id", "id", "record_id"):
        if record.get(key):
            return str(record[key])
    return ""

def clean_text(value):
    if value is None:
        return ""
    if isinstance(value, list):
        return " ".join(clean_text(x) for x in value)
    if isinstance(value, dict):
        return " ".join(clean_text(x) for x in value.values())
    return str(value).strip()

def normalise_hausa_v2(text):
    text = unicodedata.normalize("NFKC", str(text)).lower()
    text = re.sub(r"[^\w\s\-]", " ", text, flags=re.UNICODE)
    return re.sub(r"\s+", " ", text).strip()

def first_value(record, keys):
    for key in keys:
        value = record.get(key)
        if value not in (None, "", []):
            return clean_text(value)
    return ""

# -------------------- 3. Match canonical evidence cards ---------

canonical_cards_by_id = {
    get_id(r): r for r in card_canonical if get_id(r)
}

combined_records = []

for draft in card_drafts:
    evidence_id = get_id(draft)
    if not evidence_id:
        continue

    canonical = canonical_cards_by_id.get(evidence_id, {})

    hausa_text = " ".join(filter(None, [
        first_value(draft, ["topic_ha", "title_ha"]),
        first_value(draft, ["claim_ha", "evidence_ha"]),
        first_value(draft, ["source_quote_ha"]),
        first_value(draft, ["search_terms_ha"]),
    ]))

    if not hausa_text.strip():
        print(f"WARNING: No Hausa text for {evidence_id}; skipped.")
        continue

    combined_records.append({
        "record_id": evidence_id,
        "record_type": "evidence_card",
        "hausa_text": hausa_text,
        "english_text": " ".join(filter(None, [
            first_value(canonical, ["topic", "title", "claim"]),
            first_value(canonical, ["claim", "evidence", "source_quote"]),
        ])),
        "translation_status": draft.get(
            "translation_status", "draft_needs_human_review"
        ),
        "approved": bool(draft.get("approved", False)),
        "source_record": draft
    })

# -------------------- 4. Verified intervention mapping -----------

# The exact English text was verified against the five original rows.
intervention_hausa_drafts = {
    "INT001": "Fara shayar da jariri nono cikin awa ɗaya bayan haihuwa.",
    "INT002": "Bayar da alluran rigakafin yara na yau da kullum.",
    "INT003": (
        "Kula da yaran da suka kamu da gudawa ta hanyar amfani da "
        "ORS mai ƙarancin osmolarity da allunan sinadarin zinc."
    ),
    "INT004": (
        "Ƙara yawan wuraren bayar da maganin ORT domin kula da "
        "rashin ruwa a jiki."
    ),
    "INT005": "Ziyartar gidaje."
}

def normalise_english(text):
    text = unicodedata.normalize("NFKC", str(text)).lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\s\-]", " ", text)).strip()

original_by_text = {
    normalise_english(r.get("intervention", "")): r
    for r in intervention_originals
}

intervention_mapping = {
    "INT001": "HT001_ROW_1",
    "INT002": "HT001_ROW_2",
    "INT003": "HT001_ROW_3",
    "INT004": "HT001_ROW_4",
    "INT005": "HT001_ROW_5"
}

for draft in intervention_drafts:
    int_id = get_id(draft)
    if int_id not in intervention_mapping:
        continue

    original_text = first_value(draft, ["intervention_en"])
    original = original_by_text.get(normalise_english(original_text))

    if original is None:
        raise ValueError(
            f"Original intervention text could not be matched: {int_id}"
        )

    expected_row_id = intervention_mapping[int_id]
    actual_index = intervention_originals.index(original) + 1
    actual_row_id = f"HT001_ROW_{actual_index}"

    if actual_row_id != expected_row_id:
        raise ValueError(
            f"Mapping mismatch for {int_id}: "
            f"expected {expected_row_id}, found {actual_row_id}"
        )

    combined_records.append({
        "record_id": expected_row_id,
        "translation_id": int_id,
        "record_type": "intervention",
        "hausa_text": intervention_hausa_drafts[int_id],
        "english_text": original_text,
        "community": bool(original.get("community", False)),
        "phc_facility": bool(original.get("phc_facility", False)),
        "referral_facility": bool(original.get("referral_facility", False)),
        "pdf_page": original.get("pdf_page"),
        "translation_status": "draft_needs_human_review",
        "approved": False,
        "source_record": draft
    })

# -------------------- 5. Validate records ------------------------

record_ids = [r["record_id"] for r in combined_records]

if len(record_ids) != len(set(record_ids)):
    raise ValueError("Duplicate record IDs detected.")

card_count = sum(
    r["record_type"] == "evidence_card" for r in combined_records
)
intervention_count = sum(
    r["record_type"] == "intervention" for r in combined_records
)

if card_count != 11:
    raise ValueError(f"Expected 11 evidence cards; found {card_count}.")
if intervention_count != 5:
    raise ValueError(
        f"Expected 5 intervention records; found {intervention_count}."
    )

# -------------------- 6. Build separate Hausa index --------------

hausa_v2_documents = [
    normalise_hausa_v2(r["hausa_text"])
    for r in combined_records
]

hausa_v2_vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    sublinear_tf=True,
    strip_accents=None,
    token_pattern=r"(?u)\b\w+\b"
)

hausa_v2_document_matrix = hausa_v2_vectorizer.fit_transform(
    hausa_v2_documents
)

def retrieve_evidence_hausa_v2(query, top_k=5):
    query_clean = normalise_hausa_v2(query)
    if not query_clean:
        return []

    query_vector = hausa_v2_vectorizer.transform([query_clean])
    scores = (
        hausa_v2_document_matrix @ query_vector.T
    ).toarray().ravel()

    ranked = scores.argsort()[::-1][:top_k]

    return [
        {
            "rank": rank + 1,
            "record_id": combined_records[i]["record_id"],
            "record_type": combined_records[i]["record_type"],
            "score": float(scores[i]),
            "translation_status": combined_records[i]["translation_status"],
            "approved": combined_records[i]["approved"],
            "record": combined_records[i]
        }
        for rank, i in enumerate(ranked)
    ]
