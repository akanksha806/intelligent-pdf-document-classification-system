from utils.ml_classifier import classify_document_ml

text = "patient medicine diagnosis treatment"

category, confidence = classify_document_ml(text)

print(category)
print(confidence)