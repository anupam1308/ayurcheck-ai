
from pathlib import Path

from app.services.pdf_extractor import extract_text_from_pdf
from app.services.corpus_processor import clean_research_text


# Find the project's raw PDF folder
project_root = Path(__file__).resolve().parent.parent
raw_folder = project_root / "data" / "raw"


# Get all PDF files
pdf_files = list(raw_folder.glob("*.pdf"))

print("TOTAL PDF FILES:", len(pdf_files))


# Test each PDF
for pdf_path in pdf_files:

    print("\n" + "=" * 50)
    print("FILE:", pdf_path.name)

    # Extract text
    raw_text = extract_text_from_pdf(str(pdf_path))

    # Clean extracted text
    cleaned_text = clean_research_text(raw_text)

    # Calculate removed characters
    removed_characters = len(raw_text) - len(cleaned_text)

    print("RAW CHARACTERS:", len(raw_text))
    print("CLEANED CHARACTERS:", len(cleaned_text))
    print("REMOVED CHARACTERS:", removed_characters)

    # Basic quality checks
    print(
        "No leading/trailing spaces:",
        cleaned_text == cleaned_text.strip()
    )

    print(
        "No repeated spaces:",
        "  " not in cleaned_text
    )

    print(
        "Text extraction successful:",
        len(cleaned_text) > 0
    )
