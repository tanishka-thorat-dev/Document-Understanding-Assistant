from pathlib import Path
import pymupdf
from PIL import Image
import pytesseract


def extract_text(file_path):
    file_path = Path(file_path)
    extension = file_path.suffix.lower()

    if extension == ".pdf":
        text = ""

        with pymupdf.open(file_path) as pdf:
            for page in pdf:
                text += page.get_text()

        return text.strip()

    elif extension in [".png", ".jpg", ".jpeg"]:
        image = Image.open(file_path)
        return pytesseract.image_to_string(image).strip()

    elif extension == ".txt":
        return file_path.read_text(encoding="utf-8")

    else:
        raise ValueError("Unsupported document format")


if __name__ == "__main__":
    sample_file = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "sample_documents"
        / "invoice_001.txt"
    )

    extracted_text = extract_text(sample_file)

    print("========== EXTRACTED DOCUMENT TEXT ==========")
    print(extracted_text)