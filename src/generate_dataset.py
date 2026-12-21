import csv
import json
import random
from pathlib import Path
from datetime import date, timedelta

BASE_DIR = Path(__file__).resolve().parent.parent

DOCUMENT_DIR = BASE_DIR / "data" / "sample_documents"
EVALUATION_DIR = BASE_DIR / "data" / "evaluation_dataset"

DOCUMENT_DIR.mkdir(parents=True, exist_ok=True)
EVALUATION_DIR.mkdir(parents=True, exist_ok=True)

vendors = [
    "ABC Technologies",
    "Global Solutions",
    "Bright Systems",
    "NextGen Services",
    "Prime Enterprises"
]

categories = {
    "normal": 15,
    "missing_information": 5,
    "different_layout": 4,
    "invalid_amounts": 3,
    "scanned_candidates": 3
}

def generate_invoice(invoice_id, category):
    vendor = vendors[invoice_id % len(vendors)]
    invoice_date = date(2026, 1, 1) + timedelta(days=invoice_id * 3)
    due_date = invoice_date + timedelta(days=30)

    subtotal = random.randint(1000, 20000)
    tax = round(subtotal * 0.18, 2)
    total = round(subtotal + tax, 2)

    invoice = {
        "vendor": vendor,
        "invoice_number": f"INV-{1000 + invoice_id}",
        "invoice_date": invoice_date.isoformat(),
        "due_date": due_date.isoformat(),
        "subtotal": subtotal,
        "tax": tax,
        "total": total,
        "currency": "INR",
        "category": category
    }

    if category == "missing_information":
        field = random.choice(["due_date", "vendor", "tax"])
        invoice[field] = None

    elif category == "invalid_amounts":
        invoice["total"] = round(total + 500, 2)

    return invoice


def create_document(invoice, index):
    document = f"""
BUSINESS INVOICE

Vendor: {invoice['vendor'] or 'Not Provided'}
Invoice Number: {invoice['invoice_number']}
Invoice Date: {invoice['invoice_date']}
Due Date: {invoice['due_date'] or 'Not Provided'}

Subtotal: INR {invoice['subtotal']}
Tax: INR {invoice['tax'] if invoice['tax'] is not None else 'Not Provided'}
Total Amount: INR {invoice['total']}

Thank you for your business.
"""

    if invoice["category"] == "different_layout":
        document = f"""
INVOICE
{invoice['vendor']}
Reference: {invoice['invoice_number']}

Date: {invoice['invoice_date']}
Payment Deadline: {invoice['due_date']}

Amount Before Tax: {invoice['subtotal']}
GST: {invoice['tax']}
Grand Total: {invoice['total']} INR
"""

    file_path = DOCUMENT_DIR / f"invoice_{index:03}.txt"
    file_path.write_text(document.strip(), encoding="utf-8")


def main():
    random.seed(42)

    ground_truth = []
    index = 1

    for category, count in categories.items():
        for _ in range(count):
            invoice = generate_invoice(index, category)

            create_document(invoice, index)

            ground_truth.append({
                "document_id": f"invoice_{index:03}",
                **invoice
            })

            index += 1

    output_file = EVALUATION_DIR / "ground_truth.json"

    output_file.write_text(
        json.dumps(ground_truth, indent=4),
        encoding="utf-8"
    )

    print("Dataset generation completed!")
    print(f"Total invoices: {len(ground_truth)}")
    print(f"Documents saved in: {DOCUMENT_DIR}")
    print(f"Ground truth saved in: {output_file}")


if __name__ == "__main__":
    main()