import streamlit as st
import sys
from pathlib import Path

# Add project root to Python path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from ingestion.file_manager import validate_file

# Page Configuration
st.set_page_config(
    page_title="Market Intelligence Assistant",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Market Intelligence Assistant")
st.write("Upload company reports, industry reports, and research papers.")

# File uploader
uploaded_file = st.file_uploader(
    "Choose a file",
    type=["pdf", "docx", "txt"]
)

# Save uploaded file
if uploaded_file is not None:

    is_valid, message = validate_file(uploaded_file)

    if not is_valid:
        st.error(message)

    else:

        upload_folder = Path("../uploads")

        upload_folder.mkdir(exist_ok=True)

        file_path = upload_folder / uploaded_file.name

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success(
            f"File '{uploaded_file.name}' uploaded successfully!"
        )