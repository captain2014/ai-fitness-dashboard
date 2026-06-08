from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

def create_report_pdf(
    report_text: str,
    filename: str
):
    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    title = Paragraph(
        "Weekly Fitness Report",
        styles["Title"]
    )

    story.append(title)

    story.append(
        Spacer(1, 12)
    )

    report = Paragraph(
        report_text.replace(
            "\n",
            "<br/>"
        ),
        styles["BodyText"]
    )

    story.append(report)

    doc.build(story)