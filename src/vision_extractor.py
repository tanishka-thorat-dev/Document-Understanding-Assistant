
import ollama
import json
from pathlib import Path
from src.data_validator import InvoiceData


def extract_invoice_data_from_image(image_path):
    prompt = """
You are an invoice data extraction assistant.

Carefully examine the invoice image and extract:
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
3. Do not guess or invent values.
4. Amounts must be numbers.
5. Identify the actual currency shown in the invoice.
6. If multiple invoices are visible, extract the first invoice only.

Expected JSON:
{
    "vendor": null,
    "invoice_number": null,
    "invoice_date": null,
    "due_date": null,
    "subtotal": null,
    "tax": null,
    "total": null,
    "currency": null
}
"""

    response = ollama.chat(
        model="qwen2.5vl:3b",
        messages=[
            {
                "role": "user",
                "content": prompt,
                "images": [str(Path(image_path).resolve())]
            }
        ],
        format="json"
    )

    extracted_data = json.loads(
        response["message"]["content"]
    )

    validated_data = InvoiceData(**extracted_data)

    return validated_data.model_dump()
