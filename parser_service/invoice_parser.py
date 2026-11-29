
import fitz


def extract_pdf_text(pdf_file):
    """
    Extract text from an uploaded PDF invoice.
    """

    try:
        document = fitz.open(
            stream=pdf_file.read(),
            filetype="pdf"
        )

        extracted_text = ""

        for page in document:
            extracted_text += page.get_text() + "\n"

        document.close()

        if not extracted_text.strip():
            return "No readable text found in PDF."

        return extracted_text

    except Exception as error:
        return f"Error reading PDF: {error}"


def extract_invoice_text(uploaded_file):
    """
    Extract invoice text based on file type.
    """

    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        return extract_pdf_text(uploaded_file)

    elif filename.endswith(".txt"):
        return uploaded_file.getvalue().decode(
            "utf-8",
            errors="replace"
        )

    return "Unsupported file format."
