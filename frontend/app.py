# import streamlit as st
# import sys
# from pathlib import Path

# # Add project root to Python path
# sys.path.append(str(Path(__file__).resolve().parent.parent))

# from ingestion.file_manager import validate_file

# # Page Configuration
# st.set_page_config(
#     page_title="Market Intelligence Assistant",
#     page_icon="📊",
#     layout="wide"
# )

# st.title("📊 Market Intelligence Assistant")
# st.write("Upload company reports, industry reports, and research papers.")

# # File uploader
# uploaded_file = st.file_uploader(
#     "Choose a file",
#     type=["pdf", "docx", "txt"]
# )

# # Save uploaded file
# if uploaded_file is not None:

#     is_valid, message = validate_file(uploaded_file)

#     if not is_valid:
#         st.error(message)

#     else:

#         upload_folder = Path("../uploads")

#         upload_folder.mkdir(exist_ok=True)

#         file_path = upload_folder / uploaded_file.name

#         with open(file_path, "wb") as f:
#             f.write(uploaded_file.getbuffer())

#         st.success(
#             f"File '{uploaded_file.name}' uploaded successfully!"
#         )


import streamlit as st
import sys
from pathlib import Path

# Add project root
sys.path.append(
    str(
        Path(__file__).resolve().parent.parent
    )
)

from ingestion.file_manager import (
    validate_file
)

from ingestion.process_uploaded_file import (
    process_uploaded_file
)

from rag.generation.rag_only import (
    ask_rag
)

from services.news_only import (
    get_market_news
)

# ----------------------------------
# PAGE CONFIG
# ----------------------------------

st.set_page_config(
    page_title="Market Intelligence Assistant",
    page_icon="📊",
    layout="wide"
)

st.title(
    "📊 Market Intelligence Assistant"
)

st.write(
    """
Upload company reports, annual reports,
industry reports, research papers and ask
business questions.
"""
)

st.divider()

# ----------------------------------
# FILE UPLOAD
# ----------------------------------

uploaded_file = st.file_uploader(
    "Upload Document",
    type=["pdf", "docx", "txt"]
)

if uploaded_file is not None:

    is_valid, message = validate_file(
        uploaded_file
    )

    if not is_valid:

        st.error(message)

    else:

        upload_folder = Path(
            "uploads/company_reports"
        )

        upload_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        file_path = (
            upload_folder
            /
            uploaded_file.name
        )

        with open(
            file_path,
            "wb"
        ) as f:

            f.write(
                uploaded_file.getbuffer()
            )

        st.success(
            f"{uploaded_file.name} uploaded successfully."
        )

        if st.button(
            "Process Document"
        ):

            with st.spinner(
                "Processing document..."
            ):

                # stored = process_uploaded_file(
                #     str(file_path)
                # )
                company_name = uploaded_file.name.split("-")[0]

                st.session_state["company"] = company_name

                stored = process_uploaded_file(
                str(file_path),
                company=company_name,
                category="company_report"
             )

            st.success(
                f"Document processed successfully. Chunks stored: {stored}"
            )

st.divider()

# ----------------------------------
# QUESTION SECTION
# ----------------------------------

question = st.text_input(
    "Ask a business question"
)

if st.button(
    "Get Insights"
):

    if question.strip() == "":

        st.warning(
            "Please enter a question."
        )

    else:

        # ------------------------------
        # RAG ANSWER
        # ------------------------------

        with st.spinner(
            "Analyzing documents..."
        ):

            # rag_result = ask_rag(
            #     question
            # )
            rag_result = ask_rag(

            question,

            company=st.session_state.get(
             "company"
            )
         )

        st.subheader(
            "📌 Answer"
        )

        st.write(
            rag_result["answer"]
        )

        # ------------------------------
        # SOURCES
        # ------------------------------

        st.subheader(
            "📄 Sources"
        )

        for source in rag_result[
            "sources"
        ]:

            st.write(
                f"• {source}"
            )

        # ------------------------------
        # MARKET NEWS
        # ------------------------------

        with st.spinner(
            "Fetching latest market news..."
        ):

            news_results = get_market_news(
                question
            )

        st.subheader(
            "📰 Latest Market News"
        )

        for news in news_results[:5]:

            st.markdown(
                f"""
### {news['title']}

{news['content']}

{news['url']}
"""
            )