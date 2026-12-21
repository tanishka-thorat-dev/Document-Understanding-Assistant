from pydantic import BaseModel, Field, model_validator
from typing import Optional


class InvoiceData(BaseModel):
    vendor: Optional[str] = None
    invoice_number: Optional[str] = None
    invoice_date: Optional[str] = None
    due_date: Optional[str] = None

    subtotal: Optional[float] = Field(default=None, ge=0)
    tax: Optional[float] = Field(default=None, ge=0)
    total: Optional[float] = Field(default=None, ge=0)

    currency: str = "INR"

    @model_validator(mode="after")
    def check_total(self):
        if (
            self.subtotal is not None
            and self.tax is not None
            and self.total is not None
        ):
            expected_total = round(self.subtotal + self.tax, 2)

            if abs(self.total - expected_total) > 0.01:
                raise ValueError("Total does not match subtotal + tax")

        return self

if __name__ == "__main__":
    import json
    from pathlib import Path
    from pydantic import ValidationError

    BASE_DIR = Path(__file__).resolve().parent.parent
    input_file = BASE_DIR / "outputs" / "baseline_results.json"

    data = json.loads(input_file.read_text(encoding="utf-8"))

    valid_count = 0
    invalid_count = 0

    for invoice in data:
        try:
            InvoiceData(**invoice)
            valid_count += 1
        except ValidationError as error:
            invalid_count += 1
            print(f"\nInvalid: {invoice['document_id']}")
            print(error)

    print("\n========== VALIDATION SUMMARY ==========")
    print(f"Total invoices: {len(data)}")
    print(f"Valid invoices: {valid_count}")
    print(f"Invalid invoices: {invalid_count}")