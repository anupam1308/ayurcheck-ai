
PAPER_METADATA = {
    "ashwagandha_review_2023.pdf": {
        "paper_id": "AYUR001",
        "title": "An updated review on phytochemistry and molecular targets of Withania somnifera (L.) Dunal (Ashwagandha)",
        "authors": "Arsalan Bashir et al.",
        "journal": "Frontiers in Pharmacology",
        "publication_year": 2023,
        "doi": "10.3389/fphar.2023.1049334",
        "source_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10090468/",
        "license": "CC BY"
    },
    "turmeric_review_2023.pdf": {
        "paper_id": "AYUR002",
        "title": "Impacts of turmeric and its principal bioactive curcumin on human health",
        "authors": "Mohamed T. El-Saadony, Tao Yang, Sameh A. Korma, Mahmoud Sitohy, Taia A. Abd El-Mageed, Samy Selim, Soad K. Al Jaouni, Heba M. Salem, Yasser Mahmmod, Soliman M. Soliman, Shaimaa A. A. Mo'men, Walid F. A. Mosa, Nahed A. El-Wafai, Hamed E. Abou-Aly, Basel Sitohy, Mohamed E. Abd El-Hack, Khaled A. El-Tarabily, Ahmed M. Saad",
        "journal": "Frontiers in Nutrition",
        "publication_year": 2023,
        "doi": "10.3389/fnut.2022.1040259",
        "source_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9881416/",
        "license": "CC BY 4.0"
    },
    "neem_review_2024.pdf": {
        "paper_id": "AYUR003",
        "title": "Study the phytochemical, Biological and pharmacological aspects of Azadirachta indica: A review",
        "authors": "Rajaa Mosa Ismail, Hana Attiya Salman and Hiyam Jamal Ibrahim",
        "journal": "GSC Biological and Pharmaceutical Sciences",
        "publication_year": 2024,
        "doi": "10.30574/gscbps.2024.29.1.0348",
        "source_url": "https://gscbps.gsconlinepress.com/content/study-phytochemical-biological-and-pharmacological-aspects-azadirachta-indica-review",
        "license": "CC BY 4.0"
    }
}


def get_paper_metadata(filename: str):
    return PAPER_METADATA.get(filename)
