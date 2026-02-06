import pdfplumber
import re


def extract_text(file_path):
    if file_path.endswith(".pdf"):
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text
    else:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()


def extract_fields(text):
    fields = {}
    missing = []

    policy = re.search(r"policy number[:\s]*([A-Za-z0-9-]+)", text, re.I)
    damage = re.search(r"estimate amount[:\s]*([0-9,]+)", text, re.I)
    claim_type = re.search(r"claim type[:\s]*(\w+)", text, re.I)

    fields["Policy Number"] = policy.group(1) if policy else None
    fields["Estimated Damage"] = damage.group(1) if damage else None
    fields["Claim Type"] = claim_type.group(1) if claim_type else None

    for key, value in fields.items():
        if not value:
            missing.append(key)

    return fields, missing
