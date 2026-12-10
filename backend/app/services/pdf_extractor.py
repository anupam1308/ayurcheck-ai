from pypdf import PdfReader


def extract_text_from_pdf(pdf_path: str) -> str:

    # Open the PDF file
    reader = PdfReader(pdf_path)

    extracted_text = ""

    # Extract text from every page
    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            extracted_text += page_text + "\n"

    return extracted_text