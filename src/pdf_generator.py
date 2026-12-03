from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


class PDFGenerator:

    @staticmethod
    def generate_report(
        file_path,
        report_text
    ):

        document = SimpleDocTemplate(
            file_path
        )

        styles = (
            getSampleStyleSheet()
        )

        content = []

        content.append(
            Paragraph(
                "SMARTLEARN AI REPORT",
                styles["Title"]
            )
        )

        content.append(
            Spacer(
                1,
                12
            )
        )

        content.append(
            Paragraph(
                report_text.replace(
                    "\n",
                    "<br/>"
                ),
                styles["BodyText"]
            )
        )

        document.build(
            content
        )