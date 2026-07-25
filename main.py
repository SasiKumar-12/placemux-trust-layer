import os
import shutil
from fastapi import FastAPI, UploadFile, File, HTTPException
from trust_engine import parse_document, proctor_check, sign_off

app = FastAPI(title="PlaceMux AI Trust Layer")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/trust-signoff")
async def trust_signoff(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "Only PDF files are supported")

    filepath = os.path.join(UPLOAD_DIR, file.filename)
    with open(filepath, "wb") as f:
        shutil.copyfileobj(file.file, f)

    parsed = parse_document(filepath)
    proctor_result = proctor_check(parsed)
    result = sign_off(proctor_result)

    return {
        "filename": file.filename,
        "proctor_result": proctor_result,
        "sign_off": result,
    }

@app.get("/health")
def health():
    return {"status": "ok"}