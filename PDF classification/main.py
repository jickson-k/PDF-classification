import os
import PyPDF2

documents = []
labels = []

dataset_path = "dataset"

categories = ["invoice", "legal", "medical", "resume"]

for category in categories:

    folder_path = os.path.join(dataset_path, category)

    print("\nReading Folder:", folder_path)

    for pdf_file in os.listdir(folder_path):

        if pdf_file.endswith(".pdf"):

            file_path = os.path.join(folder_path, pdf_file)

            try:

                with open(file_path, "rb") as file:

                    reader = PyPDF2.PdfReader(file)

                    text = ""

                    for page in reader.pages:

                        page_text = page.extract_text()

                        if page_text:
                            text += page_text

                    print(f"{pdf_file} --> {len(text)} characters")

                    if text.strip():

                        documents.append(text)
                        labels.append(category)

            except Exception as e:

                print("Error:", pdf_file, e)

print("\nDocuments:", len(documents))
print("Labels:", len(labels))

for i in range(len(documents)):
    print(labels[i], "->", len(documents[i]), "characters")
import os
import PyPDF2
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# Store extracted text and labels
documents = []
labels = []

# Display files inside dataset folder
print("Files in dataset folder:")
print(os.listdir("dataset"))

documents = []
labels = []

dataset_path = "dataset"

categories = ["invoice", "legal", "medical", "resume"]

for category in categories:

    folder_path = os.path.join(dataset_path, category)

    print("\nReading Folder:", folder_path)

    for pdf_file in os.listdir(folder_path):

        if pdf_file.endswith(".pdf"):

            file_path = os.path.join(folder_path, pdf_file)

            try:

                with open(file_path, "rb") as file:

                    reader = PyPDF2.PdfReader(file)

                    text = ""

                    for page in reader.pages:

                        page_text = page.extract_text()

                        if page_text:
                            text += page_text

                    print(f"{pdf_file} --> {len(text)} characters")

                    if text.strip():

                        documents.append(text)
                        labels.append(category)

            except Exception as e:

                print("Error:", pdf_file, e)

print("\nDocuments:", len(documents))
print("Labels:", len(labels))
# vectorizer = TfidfVectorizer()
# X = vectorizer.fit_transform(documents)
# ...

# 

# Stop if no documents found
if len(documents) == 0:
    print("No text extracted from PDFs")
    exit()

# Convert text into numerical vectors
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(documents)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    labels,
    test_size=0.2,
    random_state=42
)

# Train model
model = MultinomialNB()

model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)
for actual, predicted in zip(y_test, y_pred):
    print(f"Actual: {actual} | Predicted: {predicted}")

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy:", round(accuracy * 100, 2), "%")

# Save model
with open("document_classifier.pkl", "wb") as f:
    pickle.dump(model, f)

with open("vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("Model Saved Successfully!")

# Test prediction
sample_text = documents[0]

sample_vector = vectorizer.transform([sample_text])

prediction = model.predict(sample_vector)

print("Predicted Class:", prediction[0])