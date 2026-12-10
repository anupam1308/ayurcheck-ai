import re


def clean_research_text(text: str) -> str:

    # Remove extra spaces, tabs and newlines
    text = re.sub(r"\s+", " ", text)

    # Remove unwanted control characters
    text = re.sub(r"[^\x20-\x7E]", " ", text)

    # Remove multiple spaces again
    text = re.sub(r"\s+", " ", text)

    return text.strip()