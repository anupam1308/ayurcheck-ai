
import re
from collections import Counter
from math import log, sqrt

from app.services.text_processor import split_sentences
from app.services.corpus_loader import load_corpus


def calculate_similarity(text1: str, text2: str) -> float:

    # Convert both texts into lowercase word lists
    words1 = re.findall(r"\b\w+\b", text1.lower())
    words2 = re.findall(r"\b\w+\b", text2.lower())

    documents = [words1, words2]

    # Create vocabulary of unique words
    vocabulary = set(words1 + words2)

    # Calculate TF-IDF for each document
    vectors = []

    for document in documents:

        word_counts = Counter(document)
        total_words = len(document)

        vector = {}

        for word in vocabulary:

            # Term Frequency
            tf = word_counts[word] / total_words if total_words else 0

            # Document Frequency
            df = sum(1 for doc in documents if word in doc)

            # Inverse Document Frequency
            idf = log((1 + len(documents)) / (1 + df)) + 1

            vector[word] = tf * idf

        vectors.append(vector)

    # Calculate Cosine Similarity
    vector1, vector2 = vectors

    dot_product = sum(
        vector1[word] * vector2[word]
        for word in vocabulary
    )

    magnitude1 = sqrt(sum(value ** 2 for value in vector1.values()))
    magnitude2 = sqrt(sum(value ** 2 for value in vector2.values()))

    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0

    score = dot_product / (magnitude1 * magnitude2)

    return round(score * 100, 2)


def compare_sentences(submitted_text: str, reference_text: str) -> list:

    submitted_sentences = split_sentences(submitted_text)
    reference_sentences = split_sentences(reference_text)

    results = []

    for submitted_sentence in submitted_sentences:

        best_match = None
        best_score = 0.0

        for reference_sentence in reference_sentences:

            score = calculate_similarity(
                submitted_sentence,
                reference_sentence
            )

            if score > best_score:
                best_score = score
                best_match = reference_sentence

        if best_score >= 20:
            status = "Potential Similarity"
        elif best_score >= 10:
            status = "Low Similarity"
        else:
            status = "No Significant Match"

        results.append({
            "submitted_sentence": submitted_sentence,
            "matched_sentence": best_match,
            "similarity_score": best_score,
            "status": status
        })

    return results


def compare_with_corpus(submitted_text: str) -> list:

    # Load all reference research papers
    corpus = load_corpus()

    submitted_sentences = split_sentences(submitted_text)

    results = []

    for submitted_sentence in submitted_sentences:

        best_match = None
        best_score = 0.0
        best_metadata = None

        # Compare against every paper
        for paper in corpus:

            paper_metadata = paper["metadata"]
            reference_sentences = split_sentences(paper["content"])

            for reference_sentence in reference_sentences:

                score = calculate_similarity(
                    submitted_sentence,
                    reference_sentence
                )

                if score > best_score:
                    best_score = score
                    best_match = reference_sentence
                    best_metadata = paper_metadata

        # Determine similarity status
        if best_score >= 20:
            status = "Potential Similarity"
        elif best_score >= 10:
            status = "Low Similarity"
        else:
            status = "No Significant Match"

        results.append({
            "submitted_sentence": submitted_sentence,
            "matched_sentence": best_match,
            "similarity_score": best_score,
            "status": status,
            "source": best_metadata
        })

    return results
