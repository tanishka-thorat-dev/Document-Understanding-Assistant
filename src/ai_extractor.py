import ollama
import json
from data_validator import InvoiceData


def extract_invoice_data(text):
    prompt = f"""
You are an invoice data extraction assistant.

Extract the following fields from the invoice:
- vendor
- invoice_number
- invoice_date
- due_date
- subtotal
- tax
- total
- currency

Rules:
1. Return only valid JSON.
2. Use null for missing information.
3. Do not guess missing values.
4. Amounts must be numbers.

Invoice text:
{text}

Expected JSON format:
{{
    "vendor": null,
    "invoice_number": null,
    "invoice_date": null,
    "due_date": null,
    "subtotal": null,
    "tax": null,
    "total": null,
    "currency": "INR"
}}
"""

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        format="json"
    )

    extracted_data = json.loads(response["message"]["content"])
    validated_data = InvoiceData(**extracted_data)
    return validated_data.model_dump()

if __name__ == "__main__":
    from pathlib import Path
    from document_processor import extract_text

    BASE_DIR = Path(__file__).resolve().parent.parent

    sample_file = (
        BASE_DIR
        / "data"
        / "sample_documents"
        / "invoice_001.txt"
    )

    text = extract_text(sample_file)
    result = extract_invoice_data(text)

    print("========== AI EXTRACTION ==========")
    print(json.dumps(result, indent=4))