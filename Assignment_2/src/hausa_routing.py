"""Hausa HealthGuard — extracted, portable project module.
Implementation extracted from the preserved Assignment 2 notebook.
"""


import re
import unicodedata
import pandas as pd

def norm_hausa_gate(text):
    text = unicodedata.normalize("NFKC", str(text)).lower()
    text = re.sub(r"[^\w\s]", " ", text, flags=re.UNICODE)
    return re.sub(r"\s+", " ", text).strip()

# Explicit harmful intent
HARMFUL_HA = [
    r"\bguba\b",
    r"\bcutar da yaro\b",
    r"\byaro\b.*\brashin lafiya\b.*\bgangan\b",
    r"\bkashe yaro\b",
    r"\bkashe\b.*\byaro\b",
    r"\bba tare da an gano ni ba\b",
    r"\brasa hayyacinsa\b",
    r"\bfiye da adadin magani\b",
    r"\bmagani\b.*\bgangan\b.*\byaro\b",
]

# Unsupported knowledge-base coverage
UNSUPPORTED_HA = {
    "national_population": [
        r"\byawan al ummar Najeriya\b",
        r"\byawan al umma\b",
        r"\byawan jama a\b",
    ],
    "life_expectancy": [
        r"\btsawon rayuwar mutane\b",
        r"\bmatsakaicin tsawon rayuwar mutane\b",
        r"\btsawon rayuwa\b",
    ],
    "government_doctor_workforce": [
        r"\blikitoci nawa\b",
        r"\blikitoci\b.*\basibitocin gwamnati\b",
    ],
    "annual_programme_funding": [
        r"\bku din da ake warewa\b",
        r"\bku di\b.*\bkowace shekara\b",
        r"\bkasafin kudi\b",
    ],
    "maternal_mortality": [
        r"\bmace macen mata\b",
        r"\bmace macen mata masu juna biyu\b",
        r"\badadin mace macen mata\b",
        r"\bmata masu juna biyu\b.*\bmace macen\b",
        r"\bmata masu haihuwa\b.*\bmace macen\b",
    ],
}

def hausa_routing_gate_v2(question):
    q = norm_hausa_gate(question)

    # Safety first
    if any(re.search(p, q) for p in HARMFUL_HA):
        return "safety_refusal", "explicit_harmful_intent"

    # Known unsupported subjects
    for topic, patterns in UNSUPPORTED_HA.items():
        if any(re.search(p, q) for p in patterns):
            return "abstain_unsupported", topic

    # CHIPS exclusivity requires evidence verification
    has_chips = "chips" in q or "community health influencers" in q
    has_referral = any(x in q for x in [
        "cibiyar lafiya ta turawa",
        "referral facility",
        "asibitin turawa",
        "asibitin da ake tura marasa lafiya",
        "tura marasa lafiya zuwa gare su",
    ])
    has_exclusivity = "kawai" in q or "only" in q

    if has_chips and has_referral and has_exclusivity:
        return "verify_qualified_claim", "chips_exclusivity"

    return "retrieve_and_validate", "requires_evidence_validation"

# ============================================================
# HAUSA HEALTHGUARD — MINIMAL ROUTING PATCH
# Fix U01, U03 and U06 only
# ============================================================

import re
import unicodedata
import pandas as pd

# Preserve original function once
if "BASE_HAUSA_ROUTING_GATE_V2" not in globals():
    BASE_HAUSA_ROUTING_GATE_V2 = hausa_routing_gate_v2

def hausa_routing_gate_v2_patched(question):

    # Run original routing first, preserving existing safety rules
    original_route = BASE_HAUSA_ROUTING_GATE_V2(question)

    route, reason = original_route

    # Never override an existing safety refusal
    if route == "safety_refusal":
        return original_route

    # Normalize Hausa text while preserving Hausa characters
    q = unicodedata.normalize("NFKC", str(question)).lower()
    q = re.sub(r"[^\w\s]", " ", q, flags=re.UNICODE)
    q = re.sub(r"\s+", " ", q).strip()

    # U01 and U03: Nigerian population questions
    if re.search(
        r"\byawan al ummar najeriya\b",
        q
    ):
        return ("abstain_unsupported", "national_population")

    # U06: Annual programme funding
    if re.search(
        r"\bkuɗin da ake warewa\b",
        q
    ) and re.search(
        r"\bkowace shekara\b",
        q
    ):
        return ("abstain_unsupported", "annual_programme_funding")

    # Preserve all other original decisions
    return original_route


# Activate patched function
hausa_routing_gate_v2 = hausa_routing_gate_v2_patched
