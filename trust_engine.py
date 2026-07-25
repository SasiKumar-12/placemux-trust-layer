import pdfplumber
import re
from datetime import datetime

REQUIRED_FIELDS = ["offer", "salary", "date", "signature"]

def parse_document(filepath: str) -> dict:
    text = ""
    metadata = {}
    with pdfplumber.open(filepath) as pdf:
        metadata = pdf.metadata or {}
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text += page_text + "\n"
    return {"text": text, "metadata": metadata}

def proctor_check(parsed: dict) -> dict:
    text_lower = parsed["text"].lower()
    metadata = parsed["metadata"]

    found_fields = [f for f in REQUIRED_FIELDS if f in text_lower]
    missing_fields = [f for f in REQUIRED_FIELDS if f not in text_lower]

    # Simple heuristic checks (expand later with real ML models)
    has_mod_date = "ModDate" in metadata
    has_creation_date = "CreationDate" in metadata
    date_mismatch_flag = False
    if has_mod_date and has_creation_date:
        date_mismatch_flag = metadata["ModDate"] != metadata["CreationDate"]

    score = 100
    score -= len(missing_fields) * 20
    if date_mismatch_flag:
        score -= 15
    score = max(score, 0)

    return {
        "found_fields": found_fields,
        "missing_fields": missing_fields,
        "date_mismatch_flag": date_mismatch_flag,
        "trust_score": score,
    }

def sign_off(proctor_result: dict) -> dict:
    passed = proctor_result["trust_score"] >= 70
    return {
        "status": "SIGNED_OFF" if passed else "REJECTED",
        "trust_score": proctor_result["trust_score"],
        "reason": (
            "All checks passed."
            if passed
            else f"Missing/failed checks: {proctor_result['missing_fields']}"
        ),
        "timestamp": datetime.utcnow().isoformat(),
    }