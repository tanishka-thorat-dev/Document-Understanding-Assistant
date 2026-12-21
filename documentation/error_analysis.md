# Error Analysis

## 1. Evaluation Overview

The system was evaluated using 30 synthetic business invoices.

Two extraction approaches were compared:
- Rule-Based Baseline using Python Regular Expressions
- AI-Based Extraction using Qwen2.5:3B through Ollama

## 2. Observed Errors

### Vendor Extraction
- Baseline accuracy: 80%
- AI accuracy: 100%
- Reason: Some invoices contain missing vendor information.
- Observation: AI handled the tested vendor variations more accurately.

### Tax Extraction
- Baseline accuracy: 86.67%
- AI accuracy: 100%
- Reason: Missing tax information and variations in invoice layouts.
- Observation: AI extracted the tested tax values correctly.

## 3. Fields With 100% Accuracy

Both approaches achieved 100% accuracy for:
- Invoice number
- Invoice date
- Due date
- Subtotal
- Total
- Currency

## 4. Key Findings

- AI extraction performed better than the baseline in the tested dataset.
- Rule-based extraction worked well for predictable formats.
- AI extraction handled the tested document variations more effectively.
- Missing information remains important for validation and human review.

## 5. Limitations

- Evaluation used synthetic documents.
- Only 30 invoices were tested.
- Real-world document layouts may produce different results.
- Larger and more diverse datasets are required for reliable conclusions.

## 6. Conclusion

The evaluation indicates that AI-based extraction can improve
information extraction for the tested invoice dataset.

However, extracted information must still undergo validation
and human review before business use.