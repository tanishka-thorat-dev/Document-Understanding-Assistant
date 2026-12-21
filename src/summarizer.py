import ollama

def summarize_invoice(invoice_data):

    prompt = f"""
You are a business document summarization assistant.

Create a short and clear summary of this invoice.

Invoice Information:
{invoice_data}

Instructions:
1. Mention the vendor name.
2. Mention the invoice number.
3. Mention the invoice date.
4. Mention the total amount and currency.
5. Mention missing information if any.
6. Do not invent information.
7. Use simple professional language.
8. Keep the summary within 4-5 sentences.

Generate the summary:
"""

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response["message"]["content"].strip()

if __name__ == "__main__":
    import json
    from pathlib import Path

    BASE_DIR = Path(__file__).resolve().parent.parent

    results_file = BASE_DIR / "outputs" / "ai_results.json"

    results = json.loads(
        results_file.read_text(encoding="utf-8")
    )

    sample_invoice = results[0]

    summary = summarize_invoice(sample_invoice)

    print("========== AI INVOICE SUMMARY ==========")
    print(summary)