
from app.services.text_processor import (
    clean_text,
    tokenize_text,
    find_exact_matches
)

submitted_text = """
Arjun leaves are used in Ayurvedic medicine for heart disease.
"""

reference_text = """
Arjun leaves are used for heart disease.
"""
print("\nCOMMON WORDS:")

submitted_words = set(tokenize_text(submitted_text))
reference_words = set(tokenize_text(reference_text))

common_words = submitted_words.intersection(reference_words)
all_words = submitted_words.union(reference_words)

similarity = len(common_words) / len(all_words) * 100

print("\nSIMILARITY:")
print(round(similarity, 2), "%")

print(common_words)

print("CLEAN TEXT:")
print(clean_text(submitted_text))

print("\nTOKENS:")
print(tokenize_text(submitted_text))

print("\nEXACT MATCHES:")
print(find_exact_matches(submitted_text, reference_text))
