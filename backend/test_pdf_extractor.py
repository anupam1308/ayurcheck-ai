from app.services.pdf_extractor import extract_text_from_pdf

pdf_path = "../data/raw/ashwagandha_review_2023.pdf"

text = extract_text_from_pdf(pdf_path)

print("EXTRACTED TEXT:")
print(text[:2000])

print("\nTOTAL CHARACTERS:", len(text))

output_path = "../data/processed/ashwagandha_review_2023.txt"

with open(output_path, "w", encoding="utf-8") as file:
    file.write(text)

print("\nExtracted text saved successfully!")