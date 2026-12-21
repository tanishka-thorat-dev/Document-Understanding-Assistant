import json
from pathlib import Path
from document_processor import extract_text
from ai_extractor import extract_invoice_data

BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENT_DIR = BASE_DIR / "data" / "sample_documents"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

results = []

for file_path in sorted(DOCUMENT_DIR.glob("*.txt")):
    print(f"Processing: {file_path.name}")

    text = extract_text(file_path)
    extracted_data = extract_invoice_data(text)

    results.append({
        "document_id": file_path.stem,
        **extracted_data
    })

output_file = OUTPUT_DIR / "ai_results.json"

output_file.write_text(
    json.dumps(results, indent=4),
    encoding="utf-8"
)

print("\n========== AI PROCESSING SUMMARY ==========")
print(f"Total documents processed: {len(results)}")
print(f"Results saved to: {output_file}")