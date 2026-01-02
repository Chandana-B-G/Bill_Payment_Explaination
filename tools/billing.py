import pytesseract
from PIL import Image
import re
import shutil
import os

# 🔐 SAFE TESSERACT SETUP (Windows)
tesseract_path = shutil.which("tesseract")

if tesseract_path is None:
    # Fallback common Windows install path
    fallback_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    if os.path.exists(fallback_path):
        pytesseract.pytesseract.tesseract_cmd = fallback_path
    else:
        raise RuntimeError(
            "Tesseract OCR not found. Please install Tesseract or add it to PATH."
        )
else:
    pytesseract.pytesseract.tesseract_cmd = tesseract_path


def extract_bill_amount(image_path):
    """
    Extract bill charges using OCR and calculate total amount
    """
    text = pytesseract.image_to_string(Image.open(image_path))

    charges = {
        "base": 0.0,
        "energy": 0.0,
        "tax": 0.0,
        "late": 0.0
    }

    patterns = {
        "base": r"base\s*charge.*?([\d]+\.\d+)",
        "energy": r"energy\s*charges.*?([\d]+\.\d+)",
        "tax": r"tax.*?([\d]+\.\d+)",
        "late": r"late\s*fee.*?([\d]+\.\d+)"
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            charges[key] = float(match.group(1))

    total = sum(charges.values())

    print("📄 OCR TEXT:\n", text)
    print("💰 CHARGES:", charges)
    print("✅ TOTAL:", total)

    return int(total), text
