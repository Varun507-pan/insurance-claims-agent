from fastapi import FastAPI, UploadFile, File
import shutil
import os

from fastapi.middleware.cors import CORSMiddleware   # ✅ ADD THIS

from app.extractor import extract_text, extract_fields
from app.routing import route_claim

app = FastAPI(title="Insurance Claims Agent API")

# ✅ ADD THIS BLOCK RIGHT AFTER app = FastAPI(...)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# Root route (prevents 404 on "/")
@app.get("/")
def home():
    return {"message": "Insurance Claims API Running ✅"}


@app.post("/process-claim/")
async def process_claim(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text
    text = extract_text(file_path)

    # Extract fields
    fields, missing = extract_fields(text)

    # Decide routing
    route, reason = route_claim(fields, missing, text)

    return {
        "extractedFields": fields,
        "missingFields": missing,
        "recommendedRoute": route,
        "reasoning": reason,
    }
