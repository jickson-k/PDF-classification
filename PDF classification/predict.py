import pickle
import PyPDF2

# Load model
model = pickle.load(open("document_classifier.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# PDF path
pdf_path = "test.pdf"

# Extract text
text = ""

with open(pdf_path, "rb") as file:

    reader = PyPDF2.PdfReader(file)

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

# Convert to vector
vector = vectorizer.transform([text])

# Predict
prediction = model.predict(vector)

print("Document Type:", prediction[0])