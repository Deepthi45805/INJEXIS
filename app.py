
from database.db import (
    initialize_database,
    save_invoice_scan,
    get_scan_history
)
from voice.voice_assistant import (
    process_voice_question,
    generate_voice_response
)
import os
import streamlit as st
initialize_database()


from parser_service.invoice_parser import extract_invoice_text

from security.prompt_guard import check_invoice_safety
from security.threat_detector import detect_suspicious_content
from security.risk_score import calculate_risk_score

from vendor.vendor_verification import (
    extract_vendor_details,
    verify_vendor
)

from services.gemini_service import generate_invoice_analysis


st.set_page_config(
    page_title="INJEXIS",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ INJEXIS")
st.subheader("AI-Powered Invoice Security Assistant")

st.write(
    "Protect your business with AI-powered invoice security."
)


def get_api_key():
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return os.getenv("GEMINI_API_KEY")


uploaded_file = st.file_uploader(
    "Upload Invoice",
    type=["pdf", "txt"]
)


if uploaded_file:

    if st.button("Scan Invoice"):

        invoice_text = extract_invoice_text(uploaded_file)

        if (
            invoice_text.startswith("Error reading PDF:")
            or invoice_text == "No readable text found in PDF."
            or invoice_text.startswith("Unsupported")
        ):
            st.error(invoice_text)

        else:

            # Security analysis
            prompt_result = check_invoice_safety(
                invoice_text
            )

            suspicious_findings = detect_suspicious_content(
                invoice_text
            )

            # Risk calculation
            risk = calculate_risk_score(
                prompt_result["threats"],
                suspicious_findings
            )

            # Vendor verification
            vendor_details = extract_vendor_details(
                invoice_text
            )

            vendor_result = verify_vendor(
                vendor_details 
            ) 
            
# Save scan information in database

save_invoice_scan(
    filename=uploaded_file.name,
    vendor_name=vendor_details["vendor_name"],
    risk_score=risk["score"],
    risk_level=risk["level"],
    vendor_status=vendor_result["status"]
)
```

## 10.7 Add scan history to your dashboard

At the very bottom of `app.py`, after your voice assistant section, paste:

<CodeBlock language="python" editable>
# Invoice Scan History

st.divider()

st.header("📊 Invoice Scan History")

history = get_scan_history()

if history:

    import pandas as pd

    columns = [
        "ID",
        "Filename",
        "Vendor",
        "Risk Score",
        "Risk Level",
        "Vendor Status",
        "Scan Date"
    ]

    history_df = pd.DataFrame(
        history,
        columns=columns
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

else:
    st.info("No invoice scans available yet.")


            # Display results
            st.header("Security Results")

            st.metric(
                "Risk Score",
                f'{risk["score"]}/100'
            )

            st.write("Risk Level:", risk["level"])

            st.header("Vendor Verification")

            st.json(vendor_details)

            st.write(
                "Status:",
                vendor_result["status"]
            )

            for issue in vendor_result["issues"]:
                st.warning(issue)

            st.header("Threat Detection")

            if prompt_result["threats"]:
                st.error("Possible prompt injection detected!")
                st.write(prompt_result["threats"])

            if suspicious_findings:
                st.warning("Suspicious content detected.")
                st.write(suspicious_findings)

            if not prompt_result["threats"] and not suspicious_findings:
                st.success("No suspicious patterns detected by current rules.")

            # Gemini AI analysis
            st.header("🤖 Gemini AI Analysis")

            api_key = get_api_key()

            if api_key:

                with st.spinner("Gemini is analyzing your invoice..."):

                    ai_result = generate_invoice_analysis(
                        api_key=api_key,
                        invoice_text=invoice_text,
                        prompt_threats=prompt_result["threats"],
                        suspicious_findings=suspicious_findings,
                        vendor_details=vendor_details
                    )

                st.markdown(ai_result)

            else:
                st.warning(
                    "Gemini API key not configured. "
                    "Configure GEMINI_API_KEY in Streamlit Secrets."
                )

            st.header("Extracted Invoice")

            st.text_area(
                "Invoice Content",
                invoice_text,
                height=250
            )

# Voice Assistant Section

st.divider()

st.header("🎤 INJEXIS Voice Assistant")

st.write(
    "Ask questions about invoice security using your voice."
)

audio_input = st.audio_input(
    "Record your question"
)

if audio_input:

    st.audio(audio_input)

    if st.button("Ask INJEXIS"):

        api_key = get_api_key()

        if not api_key:
            st.error("Please configure your Gemini API key.")

        else:

            with st.spinner("Listening to your question..."):

                answer = process_voice_question(
                    api_key,
                    audio_input.getvalue()
                )

            st.subheader("INJEXIS Response")

            st.write(answer)

            if not answer.startswith("Voice processing failed:"):

                with st.spinner("Generating voice response..."):

                    audio_response = generate_voice_response(
                        answer
                    )

                if audio_response:
                    st.audio(
                        audio_response,
                        format="audio/mp3"
                    )
                else:
                    st.warning("Voice playback could not be generated.")
