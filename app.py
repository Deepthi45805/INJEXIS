
import streamlit as st

from parser_service.invoice_parser import extract_invoice_text

from security.prompt_guard import check_invoice_safety

from security.threat_detector import detect_suspicious_content

from security.risk_score import calculate_risk_score


st.set_page_config(
    page_title="INJEXIS",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ INJEXIS")

st.subheader("AI-Powered Invoice Security Assistant")

st.write(
    "Upload an invoice and scan it for suspicious content."
)

uploaded_file = st.file_uploader(
    "Upload Invoice",
    type=["pdf", "txt"]
)

if uploaded_file:

    if st.button("Scan Invoice"):

        invoice_text = extract_invoice_text(uploaded_file)

        if invoice_text.startswith("Error reading PDF:") or invoice_text == "No readable text found in PDF.":
            st.error(invoice_text)

        else:

            prompt_result = check_invoice_safety(invoice_text)

            suspicious_findings = detect_suspicious_content(
                invoice_text
            )

            risk = calculate_risk_score(
                prompt_result["threats"],
                suspicious_findings
            )

            st.subheader("Security Scan Results")

            st.metric(
                "Risk Score",
                f'{risk["score"]}/100'
            )

            st.write("Risk Level:", risk["level"])

            if prompt_result["threats"]:
                st.error("Possible prompt injection detected!")
                st.write(prompt_result["threats"])

            if suspicious_findings:
                st.warning("Suspicious invoice content found.")
                st.write(suspicious_findings)

            if risk["level"] == "LOW":
                st.success("No major threats detected by current rules.")

            st.subheader("Extracted Invoice Text")

            st.text_area(
                "Invoice Content",
                invoice_text,
                height=250
            )
