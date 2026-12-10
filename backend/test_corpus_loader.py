from app.services.corpus_loader import load_corpus

# Load all research papers
corpus = load_corpus()

# Display corpus information
print("TOTAL PAPERS:", len(corpus))

for paper in corpus:
    print("\nPAPER ID:", paper["metadata"]["paper_id"])
    print("TITLE:", paper["metadata"]["title"])
    print("CONTENT LENGTH:", len(paper["content"]))