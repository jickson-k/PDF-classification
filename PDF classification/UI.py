import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import pickle
import PyPDF2

# Load model and vectorizer
model = pickle.load(open("document_classifier.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))


def extract_text(pdf_path):
    text = ""

    try:
        with open(pdf_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)

            for page in reader.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text

    except Exception as e:
        messagebox.showerror("Error", str(e))

    return text


def predict_document():
    pdf_path = filedialog.askopenfilename(
        filetypes=[("PDF Files", "*.pdf")]
    )

    if not pdf_path:
        return

    text = extract_text(pdf_path)

    if text.strip() == "":
        messagebox.showwarning(
            "Warning",
            "No text found in PDF!"
        )
        return

    vector = vectorizer.transform([text])

    prediction = model.predict(vector)

    result_label.config(
        text=f"Document Type: {prediction[0]}",
        fg="green"
    )


# Main Window
root = tk.Tk()
root.title("PDF Document Classifier")
root.geometry("1600x1600")
root.configure(bg="#f0f4f8")

# Load image
bg = Image.open("background.jpg")
bg = bg.resize((1600,1600))

bg_photo = ImageTk.PhotoImage(bg)

# Set background
bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Heading
title = tk.Label(
    root,
    text="PDF DOCUMENT CLASSIFIER",
    font=("Arial", 40, "bold"),
    bg="#f0f4f8",
    fg="#010305"
)
title.pack(pady=100)

# Upload Button
upload_btn = tk.Button(
    root,
    text="Upload PDF",
    font=("Arial", 25),
    bg="#3498db",
    fg="white",
    padx=20,
    pady=10,
    command=predict_document
)
upload_btn.pack()

# Result Label
result_label = tk.Label(
    root,
    text="Upload a PDF to Predict",
    font=("Arial", 35),
    bg="#f0f4f8"
)
result_label.pack(pady=40)

root.mainloop()