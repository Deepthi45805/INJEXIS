
from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_security_report(report_data):
    """Generate a downloadable PDF security report."""

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    content = []

    content.append(
        Paragraph("INJEXIS - Invoice Security Report", styles["Title"])
    )
    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "Generated on: " + datetime.now().strftime("%d-%m-%Y %H:%M"),
            styles["Normal"]
        )
    )
    content.append(Spacer(1, 20))

    fields = [
        ("Invoice Filename", report_data.get("filename", "Not available")),
        ("Vendor Name", report_data.get("vendor", "Not available")),
        ("Risk Score", report_data.get("risk_score", "Not available")),
        ("Risk Level", report_data.get("risk_level", "Not available")),
        ("Vendor Status", report_data.get("vendor_status", "Not available"))
    ]

    table_data = [["Field", "Result"]]

    for field, value in fields:
        table_data.append([
            escape(str(field)),
            escape(str(value))
        ])

    table = Table(table_data, colWidths=[2 * inch, 4 * inch])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "TOP")
    ]))

    content.append(table)
    content.append(Spacer(1, 20))

    content.append(
        Paragraph("Security Findings", styles["Heading2"])
    )

    findings = report_data.get("findings", [])

    if isinstance(findings, str):
        findings = [findings]

    if findings:
        for finding in findings:
            content.append(
                Paragraph(
                    "• " + escape(str(finding)),
                    styles["Normal"]
                )
            )
            content.append(Spacer(1, 6))
    else:
        content.append(
            Paragraph("No findings were provided.", styles["Normal"])
        )

    content.append(Spacer(1, 20))
    content.append(
        Paragraph(
            "Note: This report is based on automated checks. "
            "It does not guarantee that an invoice is completely safe.",
            styles["Italic"]
        )
    )

    document.build(content)

    pdf_bytes = buffer.getvalue()
    buffer.close()

    return pdf_bytes
