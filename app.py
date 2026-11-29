
import streamlit as st

from parser_service.invoice_parser import extract_invoice_text

from security.prompt_guard import check_invoice_safety
from security.threat_detector import detect_suspicious_content
from security.risk_score import calculate_risk_score

from vendor.vendor_verification import (
    extract_vendor_details,
    verify_vendor
)

st.set_page_config(
    page_title="INJEXIS",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ INJEXIS")
st.subheader("AI-Powered Invoice Security Assistant")

st.write("Upload and inspect your business invoices.")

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

            vendor_details = extract_vendor_details(
                invoice_text
            )

            vendor_result = verify_vendor(
                vendor_details
            )

            st.header("Security Scan Results")

            st.metric("Risk Score", f'{risk["score"]}/100')
            st.write("Risk Level:", risk["level"])

            st.header("Vendor Verification")

            st.write("Vendor Details")

            st.json(vendor_details)

            st.write("Verification Status:", vendor_result["status"])

            if vendor_result["issues"]:
                for issue in vendor_result["issues"]:
                    st.warning(issue)
            else:
                st.success("Basic vendor checks passed.")

            st.header("Threat Detection")

            if prompt_result["threats"]:
                st.error("Possible prompt injection detected!")
                st.write(prompt_result["threats"])

            if suspicious_findings:
                st.warning("Suspicious content detected.")
                st.write(suspicious_findings)

            if not prompt_result["threats"] and not suspicious_findings:
                st.success("No suspicious patterns detected by current rules.")

            st.header("Extracted Invoice Text")

            st.text_area(
                "Invoice Content",
                invoice_text,
                height=250
            )
