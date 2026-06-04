from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Training Data
x = [
    "invoice gst payment amount tax balance",
    "agreement contract legal dispute parties",
    "patient diagnosis treatment prescription symptoms",
    "research methodology journal study conclusion",
    "resume skills education experience linkedin"
]

# Labels
y = [
    "Finance",
    "Legal",
    "Medical",
    "Research",
    "Resume"
]

# Text → Numbers
cv = CountVectorizer()

x_new = cv.fit_transform(x)

# Naive Bayes Model
classifier = MultinomialNB()

classifier.fit(x_new, y)

def classify_document_ml(text):

    test_new = cv.transform([text])

    prediction = classifier.predict(test_new)[0]

    confidence = round(
        max(classifier.predict_proba(test_new)[0]) * 100,
        2
    )

    return prediction, confidence