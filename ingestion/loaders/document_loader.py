import fitz
from docx import Document
from pathlib import Path

def extract_pdf_text(file_path):

    text = ""

    pdf = fitz.open(file_path)

    for page in pdf:
        text += page.get_text()

    pdf.close()

    return text

def extract_docx_text(file_path):

    doc = Document(file_path)

    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text

def extract_txt_text(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()
    
def load_document(file_path):

    extension = file_path.split(".")[-1].lower()

    if extension == "pdf":
        return extract_pdf_text(file_path)

    elif extension == "docx":
        return extract_docx_text(file_path)

    elif extension == "txt":
        return extract_txt_text(file_path)

    else:
        raise ValueError("Unsupported file type")
    


def load_documents(folder_path):

    documents = []

    folder = Path(folder_path)

    for file in folder.rglob("*"):

        if file.is_file():

            extension = file.suffix.lower()

            if extension in [".pdf", ".docx", ".txt"]:

                try:

                    text = load_document(str(file))

                    documents.append(
                        {
                            "source": file.name,
                            "path": str(file),
                            "text": text
                        }
                    )

                except Exception as e:

                    print(f"Error processing {file.name}: {e}")

    return documents