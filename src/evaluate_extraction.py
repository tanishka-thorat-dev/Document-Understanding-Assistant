import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"
EVALUATION_DIR = BASE_DIR / "data" / "evaluation_dataset"

FIELDS = [
    "vendor",
    "invoice_number",
    "invoice_date",
    "due_date",
    "subtotal",
    "tax",
    "total",
    "currency"
]


def values_match(expected, actual):
    if expected is None:
        return actual is None

    if actual is None:
        return False

    if isinstance(expected, (int, float)):
        try:
            return abs(float(expected) - float(actual)) <= 0.01
        except (ValueError, TypeError):
            return False

    return str(expected).strip().lower() == str(actual).strip().lower()


def evaluate_results(ground_truth, predictions):
    prediction_map = {
        item["document_id"]: item
        for item in predictions
    }

    metrics = {}

    for field in FIELDS:
        correct = 0
        expected_present = 0
        extracted_present = 0

        for actual_record in ground_truth:
            document_id = actual_record["document_id"]
            predicted = prediction_map.get(document_id, {})
            expected = actual_record.get(field)
            actual = predicted.get(field)

            if expected is not None:
                expected_present += 1

            if actual is not None:
                extracted_present += 1

            if values_match(expected, actual):
                correct += 1

        accuracy = (
            correct / len(ground_truth) * 100
            if ground_truth else 0
        )

        completeness = (
            sum(
                1 for record in ground_truth
                if record.get(field) is not None
                and prediction_map.get(record["document_id"], {}).get(field) is not None
            ) / expected_present * 100
            if expected_present else 0
        )

        metrics[field] = {
            "accuracy_percent": round(accuracy, 2),
            "completeness_percent": round(completeness, 2),
            "correct": correct,
            "total": len(ground_truth)
        }

    return metrics


def main():
    ground_truth = json.loads(
        (EVALUATION_DIR / "ground_truth.json").read_text(encoding="utf-8")
    )

    baseline = json.loads(
        (OUTPUT_DIR / "baseline_results.json").read_text(encoding="utf-8")
    )

    ai_results = json.loads(
        (OUTPUT_DIR / "ai_results.json").read_text(encoding="utf-8")
    )

    baseline_metrics = evaluate_results(ground_truth, baseline)
    ai_metrics = evaluate_results(ground_truth, ai_results)

    report = {
        "total_documents": len(ground_truth),
        "baseline": baseline_metrics,
        "ai": ai_metrics
    }

    report_file = OUTPUT_DIR / "evaluation_report.json"

    report_file.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print("\n========== BASELINE VS AI EVALUATION ==========")

    for field in FIELDS:
        print(f"\nField: {field}")
        print(
            f"Baseline Accuracy: "
            f"{baseline_metrics[field]['accuracy_percent']}%"
        )
        print(
            f"AI Accuracy: "
            f"{ai_metrics[field]['accuracy_percent']}%"
        )
        print(
            f"Baseline Completeness: "
            f"{baseline_metrics[field]['completeness_percent']}%"
        )
        print(
            f"AI Completeness: "
            f"{ai_metrics[field]['completeness_percent']}%"
        )

    print(f"\nEvaluation report saved to: {report_file}")


if __name__ == "__main__":
    main()