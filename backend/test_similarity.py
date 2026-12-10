
from app.services.similarity import compare_with_corpus


submitted_text = """
Ashwagandha is traditionally used to reduce stress and anxiety.
Turmeric contains curcumin which has several health benefits.
Neem is known for its medicinal properties.
"""


results = compare_with_corpus(submitted_text)


print("TOTAL MATCHES:", len(results))

for result in results:

    print("\n" + "=" * 50)

    print("SUBMITTED:", result["submitted_sentence"])

    print("MATCHED:", result["matched_sentence"])

    print("SIMILARITY SCORE:", result["similarity_score"])

    print("STATUS:", result["status"])

    if result["source"]:
        print("SOURCE PAPER:", result["source"]["paper_id"])
        print("SOURCE TITLE:", result["source"]["title"])
