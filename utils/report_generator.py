from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

print("REPORT GENERATOR LOADED")

def generate_pdf_report(results):

    pdf = SimpleDocTemplate("output/classification_report.pdf")

    styles = getSampleStyleSheet()

    content = []

    title = Paragraph("PDF Classification Report", styles["Title"])

    content.append(title)
    content.append(Spacer(1, 12))

    for item in results:

        line = Paragraph(
            f"{item['File Name']} → {item['Category']} → {item['Confidence']}",
            styles["BodyText"]
        )

        content.append(line)

    pdf.build(content)

    print("PDF Report Generated!")