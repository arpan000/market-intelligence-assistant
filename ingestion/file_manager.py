from pathlib import Path

ALLOWED_EXTENSIONS = ["pdf", "docx", "txt"]
MAX_FILE_SIZE_MB = 20


def validate_file(uploaded_file):

    # Check extension
    extension = uploaded_file.name.split(".")[-1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        return False, "Unsupported file type"

    # Check empty file
    if uploaded_file.size == 0:
        return False, "File is empty"

    # Check size
    max_size_bytes = MAX_FILE_SIZE_MB * 1024 * 1024

    if uploaded_file.size > max_size_bytes:
        return False, "File exceeds 20 MB limit"

    return True, "File is valid"