import re
import json
from pathlib import Path
from document_processor import extract_text


def extract_invoice_data(text):
    patterns = {
        "vendor": r"Vendor:\s*(.+)",
        "invoice_number": r"(?:Invoice Number|Reference):\s*(.+)",
        "invoice_date": r"(?:Invoice Date|Date):\s*(\d{4}-\d{2}-\d{2})",
        "due_date": r"(?:Due Date|Payment Deadline):\s*(\d{4}-\d{2}-\d{2})",
        "subtotal": r"(?:Subtotal|Amount Before Tax):\s*(?:INR\s*)?([\d,.]+)",
        "tax": r"(?:Tax|GST):\s*(?:INR\s*)?([\d,.]+)",
        "total": r"(?:Total Amount|Grand Total):\s*(?:INR\s*)?([\d,.]+)"
    }

    extracted_data = {}

    for field, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            value = match.group(1).strip()

            if field in ["subtotal", "tax", "total"]:
                value = float(value.replace(",", ""))

            extracted_data[field] = value
        else:
            extracted_data[field] = None

    extracted_data["currency"] = "INR"

    return extracted_data


if __name__ == "__main__":
    sample_file = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "sample_documents"
        / "invoice_001.txt"
    )

    text = extract_text(sample_file)
    result = extract_invoice_data(text)

    print("========== BASELINE EXTRACTION ==========")
    print(json.dumps(result, indent=4))