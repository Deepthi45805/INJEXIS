
import streamlit as st

st.set_page_config(
    page_title="INJEXIS",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ INJEXIS")
st.subheader("AI-Powered Invoice Security Assistant")

st.write(
    "Protect your business by identifying "
    "suspicious invoices and potential security threats."
)

uploaded_file = st.file_uploader(
    "Upload your invoice",
    type=["pdf", "txt"]
)

if uploaded_file:
    st.success("Invoice uploaded successfully!")
    st.write("Filename:", uploaded_file.name)

    if st.button("Scan Invoice"):
        st.info("Invoice scanning module will be connected next.")
