from data_validator import InvoiceData


def review_invoice(extracted_data):
    print("\n========== HUMAN REVIEW ==========")

    for field, value in extracted_data.items():
        print(f"{field}: {value}")

    print("\nReview the extracted information carefully.")

    approval = input(
        "\nDo you approve this invoice data? (yes/no): "
    ).strip().lower()

    if approval == "yes":
        return {
            "status": "approved",
            "data": extracted_data
        }

    elif approval == "no":
        print("\nEnter corrected values. Press Enter to keep existing values.")

        corrected_data = extracted_data.copy()

        for field, value in extracted_data.items():
            new_value = input(f"{field} [{value}]: ").strip()

            if new_value:
                corrected_data[field] = new_value

        try:
            validated_data = InvoiceData(**corrected_data)

            return {
                "status": "corrected",
                "data": validated_data.model_dump()
            }

        except Exception as error:
            print("\nValidation failed:")
            print(error)

            return {
                "status": "rejected",
                "data": corrected_data
            }

    return {
        "status": "rejected",
        "data": extracted_data
    }

if __name__ == "__main__":
    import json
    from pathlib import Path
    from ai_extractor import extract_invoice_data
    from document_processor import extract_text

    BASE_DIR = Path(__file__).resolve().parent.parent

    sample_file = (
        BASE_DIR
        / "data"
        / "sample_documents"
        / "invoice_001.txt"
    )

    text = extract_text(sample_file)
    extracted_data = extract_invoice_data(text)

    result = review_invoice(extracted_data)

    print("\n========== REVIEW RESULT ==========")
    print(json.dumps(result, indent=4))