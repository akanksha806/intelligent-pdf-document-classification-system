def classify_document(text):

    text = text.lower()

    categories = {
        "Finance": [
            "invoice",
            "gst",
            "payment",
            "amount",
            "tax",
            "balance"
        ],

        "Legal": [
            "agreement",
            "contract",
            "parties",
            "governing law",
            "termination",
            "liability",
            "dispute"
        ],

        "Medical": [
            "patient",
            "diagnosis",
            "treatment",
            "prescription",
            "symptoms"
        ],

        "Research": [
            "research",
            "abstract",
            "methodology",
            "conclusion",
            "journal",
            "study"
        ],

        "Resume": [
            "skills",
            "education",
            "experience",
            "resume",
            "linkedin"
        ]
    }

    scores = {}

    for category, keywords in categories.items():

        score = 0

        for keyword in keywords:
            score += text.count(keyword)

        scores[category] = score

    best_category = max(scores, key=scores.get)

    if scores[best_category] == 0:
        return "Unknown", 0

    best_score = scores[best_category]

    total_score = sum(scores.values())

    confidence = (best_score / total_score) * 100
    print(scores)

    return best_category, round(confidence, 2)