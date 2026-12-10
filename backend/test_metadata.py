
from app.services.metadata import PAPER_METADATA

required_fields = [
    "paper_id",
    "title",
    "authors",
    "journal",
    "publication_year",
    "doi",
    "source_url",
    "license"
]


for filename, metadata in PAPER_METADATA.items():

    missing_fields = [
        field
        for field in required_fields
        if not metadata.get(field)
    ]

    print("\nFILE:", filename)

    if missing_fields:
        print("Missing fields:", missing_fields)
    else:
        print("All metadata fields present")
