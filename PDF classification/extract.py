import PyPDF2

pdf_files = [
    "Invoice Sample 1 - Electronics.pdf",
    "Invoice Sample 2 - Grocery.pdf",
    "Invoice Sample 3 - Hospital.pdf",
    "Invoice Sample 4 - Vehicle Service.pdf",
    "Invoice Sample 5 - Software Subscription.pdf",

    "Deed-of-Adoption-LawRato2.pdf",
    "Deed-of-family-settlement.pdf",
    "Memorandum-Recording-Family-Settlem.pdf",
    "Memorandum-Recording-Family.pdf",
    "Separation-Agreement-between.pdf",

    "Medical-Records-Release-Formpdf (1).pdf",
    "Medical-Records-Release-Formpdf (2).pdf",
    "Medical-Records-Release-Formpdf (3).pdf",
    "Medical-Records-Release-Formpdf.pdf",
    "Sample-Medical-Records-Release-Formpdf.pdf",

    "Cloud Engineer Resume.pdf",
    "Data Analyst Resume.pdf",
    "Full Stack Developer Resume.pdf",
    "Machine Learning Engineer Resume.pdf",
    "Software Engineer Resume.pdf"
]

all_text = ""

for pdf_file in pdf_files:
    try:
        with open(pdf_file, "rb") as file:
            reader = PyPDF2.PdfReader(file)

            for page in reader.pages:
                text = page.extract_text()
                if text:
                    all_text += text + "\n"

        print(f"Read: {pdf_file}")

    except Exception as e:
        print(f"Error reading {pdf_file}: {e}")

print("\n===== EXTRACTED TEXT =====\n")
print(all_text)