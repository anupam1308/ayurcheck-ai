from pathlib import Path

from app.services.pdf_extractor import extract_text_from_pdf
from app.services.corpus_processor import clean_research_text
from app.services.metadata import get_paper_metadata


def load_corpus():

    project_root = Path(__file__).resolve().parents[3]
    raw_folder = project_root / "data" / "raw"

    corpus = []

    for pdf_path in raw_folder.glob("*.pdf"):

        metadata = get_paper_metadata(pdf_path.name)

        # Skip PDFs without registered metadata
        if metadata is None:
            print(f"Metadata not found: {pdf_path.name}")
            continue

        raw_text = extract_text_from_pdf(str(pdf_path))
        cleaned_text = clean_research_text(raw_text)

        paper = {
            "metadata": metadata,
            "content": cleaned_text
        }

        corpus.append(paper)

    return corpus