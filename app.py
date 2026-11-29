
import streamlit as st
from parser_service.invoice_parser import extract_invoice_text

st.set_page_config(
    page_title="INJEXIS",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ INJEXIS")
st.subheader("AI-Powered Invoice Security Assistant")

st.write(
    "Upload your invoice to extract and inspect its contents."
)

uploaded_file = st.file_uploader(
    "Upload Invoice",
    type=["pdf", "txt"]
)

if uploaded_file:

    st.success("Invoice uploaded successfully!")

    if st.button("Extract Invoice Text"):

        extracted_text = extract_invoice_text(uploaded_file)

        st.subheader("Extracted Invoice Content")

        st.text_area(
            "Invoice Text",
            extracted_text,
            height=300
        )
