# PlaceMux — AI Trust Layer (Offers & E-Sign)

**Task 15 · Phase 2 · Week 4 · AI/ML Engineer**
Altrodav Technologies Pvt. Ltd. — Industry Immersion Program

## Overview

This service implements an **AI Trust Sign-Off** layer for offer documents. It parses an uploaded PDF (e.g., an offer letter), runs proctoring checks against required fields and document metadata, and issues a `SIGNED_OFF` or `REJECTED` decision along with a trust score.

## Focus

Sign off parsing and proctoring on offer documents before they are trusted for e-signature.

## What Was Built

- **Document parser** — extracts text and metadata from uploaded PDFs using `pdfplumber`.
- **Proctoring engine** — checks for required fields (`offer`, `salary`, `date`, `signature`) and flags metadata inconsistencies (e.g., creation date vs. modification date mismatch).
- **Trust scoring** — computes a 0–100 trust score based on proctoring results.
- **Sign-off decision** — returns `SIGNED_OFF` if the trust score is ≥ 70, otherwise `REJECTED`, with a reason.
- **FastAPI REST endpoint** — `/trust-signoff` accepts a PDF upload and returns the full proctoring + sign-off result as JSON.

## Tech Stack

- Python 3.13
- FastAPI + Uvicorn
- pdfplumber (PDF parsing)
- Pydantic

## Project Structure

```
placemux-trust-layer/
├── main.py              # FastAPI app and /trust-signoff endpoint
├── trust_engine.py       # Parsing, proctoring, and sign-off logic
├── requirements.txt
├── uploads/              # Uploaded PDFs (runtime, not committed)
└── README.md
```

## Setup

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

pip install -r requirements.txt
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the interactive Swagger UI.

## API

### `POST /trust-signoff`

Upload a PDF file. Returns:

```json
{
  "filename": "sample_offer.pdf",
  "proctor_result": {
    "found_fields": ["offer", "salary", "date", "signature"],
    "missing_fields": [],
    "date_mismatch_flag": true,
    "trust_score": 85
  },
  "sign_off": {
    "status": "SIGNED_OFF",
    "trust_score": 85,
    "reason": "All checks passed.",
    "timestamp": "2026-07-25T06:20:53.439123"
  }
}
```

### `GET /health`

Returns `{"status": "ok"}` — basic liveness check.

## Demo Results

| Test Case | Fields Found | Trust Score | Result |
|---|---|---|---|
| Incomplete offer PDF | `date` only | 40 | `REJECTED` |
| Complete offer PDF | all 4 fields | 85 | `SIGNED_OFF` |

## Done When ✅

- [x] AI trust sign-off feature implemented and functional
- [x] Parsing and proctoring logic verified with both passing and failing test cases
- [x] Demoable via Swagger UI at `/docs`

## Future Improvements

- Real signature/e-sign cryptographic verification instead of keyword matching
- OCR support for scanned (non-text) PDFs
- ML-based anomaly detection instead of rule-based heuristics
- Persistent storage (database) instead of local `uploads/` folder
