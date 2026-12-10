
import re


def clean_text(text: str) -> str:
    # Convert text to lowercase
    text = text.lower()

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    # Remove unnecessary punctuation
    text = re.sub(r"[^\w\s]", "", text)

    return text.strip()


def tokenize_text(text: str) -> list:
    cleaned_text = clean_text(text)

    # Split text into individual words
    tokens = cleaned_text.split()

    return tokens


def split_sentences(text: str) -> list:
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())

    return [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]


def find_exact_matches(
    submitted_text: str,
    reference_text: str
) -> list:

    submitted_sentences = split_sentences(submitted_text)
    reference_sentences = split_sentences(reference_text)

    # Normalize reference sentences
    reference_cleaned = {
        clean_text(sentence)
        for sentence in reference_sentences
    }

    matches = []

    for sentence in submitted_sentences:
        cleaned_sentence = clean_text(sentence)

        if cleaned_sentence in reference_cleaned:
            matches.append(sentence)

    return matches
