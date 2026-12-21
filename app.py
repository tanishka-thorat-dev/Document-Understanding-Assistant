
import sys
import json
import tempfile
from pathlib import Path

import streamlit as st

# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
SRC_DIR = BASE_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

from document_processor import extract_text
from ai_extractor import extract_invoice_data
from summarizer import summarize_invoice
from data_validator import InvoiceData
from src.vision_extractor import extract_invoice_data_from_image


st.set_page_config(
    page_title="Document Understanding Assistant",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F4F7FC;
}

header[data-testid="stHeader"] {
    background-color: #F4F7FC;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #101D35;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

.sidebar-brand {
    font-size: 22px;
    font-weight: 800;
    padding: 15px 0 5px 0;
}

.sidebar-subtitle {
    font-size: 12px;
    color: #AAB9D1 !important;
    margin-bottom: 35px;
}

.sidebar-label {
    font-size: 11px;
    font-weight: 700;
    color: #91A4C3 !important;
    letter-spacing: 1.5px;
    margin-top: 25px;
    margin-bottom: 12px;
}

/* Main heading */

.main-heading {
    font-size: 30px;
    font-weight: 800;
    color: #14233D;
    margin-bottom: 5px;
}

.main-description {
    font-size: 14px;
    color: #718096;
    margin-bottom: 25px;
}

/* Hero section */

.hero {
    background: linear-gradient(120deg, #142644, #244D83);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h2 {
    color: white;
    font-size: 25px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #D5E2F4;
    font-size: 14px;
    margin-bottom: 0;
}

/* Cards */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #E6ECF4;
    border-radius: 15px;
}

.section-heading {
    color: #172B4D;
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 12px;
}

.small-label {
    color: #7B8BA5;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    color: #172B4D;
    font-size: 23px;
    font-weight: 800;
}

/* Buttons */

.stButton > button {
    background-color: #245B9E;
    color: white;
    border: none;
    border-radius: 9px;
    min-height: 43px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #183F73;
    color: white;
    border: none;
}

.stDownloadButton > button {
    border-radius: 9px;
    font-weight: 600;
}

/* Inputs */

.stTextInput input {
    border-radius: 8px;
    border: 1px solid #DCE4EF;
    background-color: #FFFFFF;
}

[data-testid="stFileUploader"] {
    background-color: #F8FAFE;
    border: 1px dashed #9BB6D8;
    border-radius: 12px;
    padding: 15px;
}

/* Dividers */

hr {
    border-color: #E7EDF5;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        '<div class="sidebar-brand">📄 DocuMind AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-subtitle">Intelligent Document Processing</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-label">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.markdown("📊  Dashboard")
    st.markdown("📁  Document Processing")
    st.markdown("🔍  Data Extraction")
    st.markdown("📝  AI Summarization")
    st.markdown("✅  Human Review")

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-label">SYSTEM INFORMATION</div>',
        unsafe_allow_html=True
    )

    st.markdown("🤖 Text Model: Qwen2.5:3B")
    st.markdown("👁️ Vision Model: Qwen2.5-VL:3B")
    st.markdown("⚙️ Engine: Ollama")
    st.markdown("🔒 Processing: Local AI")

    st.markdown("---")

    st.caption("Arrowstack AI Internship Project")


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-heading">Document Understanding Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-description">'
    'Extract, understand and summarize business documents using AI.'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h2>Intelligent Invoice Processing</h2>
    <p>
        Transform unstructured business invoices into accurate,
        validated and structured information with AI.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DASHBOARD METRICS
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="small-label">AI MODELS</div>
    <div class="metric-value">Qwen2.5 + VL</div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="small-label">DOCUMENT TYPE</div>
    <div class="metric-value">Invoices</div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="small-label">PROCESSING MODE</div>
    <div class="metric-value">Local AI</div>
    """, unsafe_allow_html=True)


st.write("")


# --------------------------------------------------
# DOCUMENT UPLOAD
# --------------------------------------------------

with st.container(border=True):

    st.markdown(
        '<div class="section-heading">📤 Upload Your Document</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Upload an invoice document to extract important business information."
    )

    uploaded_file = st.file_uploader(
        "Choose a document",
        type=["pdf", "png", "jpg", "jpeg", "txt"],
        help="Supported formats: PDF, PNG, JPG, JPEG and TXT"
    )

    if uploaded_file:
        st.success(f"Document selected: {uploaded_file.name}")

    process_button = st.button(
        "🚀 Process Document",
        use_container_width=True,
        disabled=uploaded_file is None
    )


# --------------------------------------------------
# DOCUMENT PROCESSING
# --------------------------------------------------

if process_button and uploaded_file is not None:

    try:

        with st.spinner(
            "AI is processing your invoice. Please wait..."
        ):

            file_extension = Path(uploaded_file.name).suffix.lower()

            # Create temporary document
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=file_extension
            ) as temporary_file:

                temporary_file.write(uploaded_file.getvalue())
                temporary_path = Path(temporary_file.name)

            try:

                # IMAGE PROCESSING - VISION AI
                if file_extension in [".png", ".jpg", ".jpeg"]:

                    invoice_data = extract_invoice_data_from_image(
                        temporary_path
                    )

                # PDF AND TEXT PROCESSING
                else:

                    extracted_text = extract_text(temporary_path)

                    if not extracted_text.strip():
                        raise ValueError(
                            "No readable text found in the uploaded document."
                        )

                    invoice_data = extract_invoice_data(extracted_text)

                # AI SUMMARIZATION
                summary = summarize_invoice(invoice_data)

            finally:

                # Remove temporary file
                temporary_path.unlink(missing_ok=True)

        # Save results
        st.session_state["invoice_data"] = invoice_data
        st.session_state["summary"] = summary
        st.session_state["document_name"] = uploaded_file.name

        # Reset previous approval when a new document is processed
        st.session_state.pop("approved_data", None)
        st.session_state.pop("approval_status", None)

        st.success("Document processed successfully!")

    except Exception as error:

        st.error(f"Processing failed: {error}")


# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

if "invoice_data" in st.session_state:

    invoice_data = st.session_state["invoice_data"]

    st.write("")
    st.divider()

    st.markdown(
        '<div class="section-heading">📋 Processing Results</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"Document: {st.session_state['document_name']}"
    )

    # ----------------------------------------------
    # AI SUMMARY
    # ----------------------------------------------

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">🤖 AI-Generated Summary</div>',
            unsafe_allow_html=True
        )

        st.write(st.session_state["summary"])

    # ----------------------------------------------
    # EXTRACTED INFORMATION
    # ----------------------------------------------

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">🔍 Extracted Information</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        fields = [
            ("Vendor", "vendor"),
            ("Invoice Number", "invoice_number"),
            ("Invoice Date", "invoice_date"),
            ("Due Date", "due_date"),
            ("Subtotal", "subtotal"),
            ("Tax", "tax"),
            ("Total", "total"),
            ("Currency", "currency")
        ]

        for index, (label, key) in enumerate(fields):

            target_col = col1 if index % 2 == 0 else col2

            with target_col:

                value = invoice_data.get(key)

                st.markdown(f"**{label}**")

                st.write(
                    "Not available" if value is None else str(value)
                )

    # ----------------------------------------------
    # HUMAN REVIEW
    # ----------------------------------------------

    st.write("")

    with st.container(border=True):

        st.markdown(
            '<div class="section-heading">✏️ Human Review & Correction</div>',
            unsafe_allow_html=True
        )

        st.caption(
            "Review the extracted information and correct any mistakes "
            "before validating."
        )

        with st.form("invoice_review_form"):

            edited_data = {}

            col1, col2 = st.columns(2)

            for index, (label, key) in enumerate(fields):

                target_col = col1 if index % 2 == 0 else col2

                with target_col:

                    original_value = invoice_data.get(key)

                    edited_value = st.text_input(
                        label,
                        value=(
                            "" if original_value is None
                            else str(original_value)
                        ),
                        key=f"review_{key}"
                    )

                    edited_data[key] = edited_value

            validate_button = st.form_submit_button(
                "✅ Validate & Approve",
                use_container_width=True
            )

        if validate_button:

            try:

                # Convert monetary fields into numbers
                for key in ["subtotal", "tax", "total"]:

                    value = edited_data[key].strip()

                    edited_data[key] = (
                        float(value) if value else None
                    )

                # Convert empty text fields into None
                for key in [
                    "vendor",
                    "invoice_number",
                    "invoice_date",
                    "due_date",
                    "currency"
                ]:

                    edited_data[key] = (
                        edited_data[key].strip() or None
                    )

                # Validate using Pydantic
                validated_data = InvoiceData(**edited_data)

                st.session_state["approved_data"] = (
                    validated_data.model_dump()
                )

                st.session_state["approval_status"] = "approved"

                st.success(
                    "Invoice information successfully validated and approved!"
                )

            except Exception as error:

                st.session_state["approval_status"] = "invalid"

                st.error(
                    f"Validation failed. Please review the information: {error}"
                )

    # ----------------------------------------------
    # FINAL STRUCTURED OUTPUT
    # ----------------------------------------------

    if st.session_state.get("approval_status") == "approved":

        st.write("")

        with st.container(border=True):

            st.markdown(
                '<div class="section-heading">📦 Final Structured Output</div>',
                unsafe_allow_html=True
            )

            final_data = st.session_state["approved_data"]

            st.json(final_data)

            json_data = json.dumps(
                final_data,
                indent=4
            )

            st.download_button(
                label="⬇️ Download JSON",
                data=json_data,
                file_name="invoice_extracted_data.json",
                mime="application/json",
                use_container_width=True
            )

    # ----------------------------------------------
    # VALIDATION STATUS
    # ----------------------------------------------

    status = st.session_state.get("approval_status")

    if status == "approved":
        st.success("✅ Validation Status: Approved")

    elif status == "invalid":
        st.warning("⚠️ Validation Status: Requires Correction")


else:

    st.info(
        "Upload an invoice and click Process Document to get started."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.write("")
st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#8290A6; font-size:12px;">
        Document Understanding Assistant |
        Powered by Python, Streamlit, Ollama & Qwen2.5-VL
        <br>
        Arrowstack AI Internship Project
    </div>
    """,
    unsafe_allow_html=True
)
