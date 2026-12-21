# Document Understanding Assistant

An AI-powered document processing application developed during the **Arrowstack Artificial Intelligence Internship**. It extracts important information from business invoices, generates summaries, validates extracted data, and provides structured JSON output.

## Project Objective

To simplify business document processing by combining AI-based information extraction, document parsing, structured data validation, and human review.

## Key Features

- Upload PDF, PNG, JPG, JPEG, and TXT documents.
- Extract invoice information automatically.
- Process images using Vision AI.
- Extract vendor details, invoice numbers, dates, subtotal, tax, total, and currency.
- Generate AI-powered invoice summaries.
- Validate extracted information using Pydantic.
- Review and manually correct extracted information.
- Export structured results in JSON format.
- Compare rule-based extraction with AI-based extraction.
- Handle missing information and invalid data.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Interactive web interface |
| Ollama | Local AI model execution |
| Qwen2.5:3B | Text-based AI extraction |
| Qwen2.5-VL:3B | Image-based invoice understanding |
| PyMuPDF | PDF text extraction |
| Pydantic | Data validation |
| Regular Expressions | Baseline extraction |
| Pandas | Dataset and evaluation analysis |
| Pytest | Testing |
| JSON | Structured data output |

## Evaluation

The system was evaluated using **30 synthetic business invoices**.

Two approaches were compared:
- Rule-Based Baseline Extraction
- AI-Based Extraction using Qwen2.5:3B

The AI approach achieved 100% accuracy across the eight evaluated invoice fields on this test dataset. Results are limited to the tested synthetic documents.

## Project Structure

```text
Document-Understanding-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── sample_documents/
│   └── evaluation_dataset/
│
├── documentation/
│
├── outputs/
│
└── src/
```

## How to Run

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Install Ollama and pull the required models:

```bash
ollama pull qwen2.5:3b
ollama pull qwen2.5vl:3b
```

5. Start the application:

```bash
streamlit run app.py
```

## Internship

**Arrowstack – Artificial Intelligence Internship**

Project 2: Document Understanding Assistant