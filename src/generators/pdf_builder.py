import os
import re
from fpdf import FPDF


class PDFBuilder:
    """Pure-Python Markdown-to-PDF builder using fpdf2."""

    REPLACEMENTS = {
        "\u202f": " ",
        "\u00a0": " ",
        "\u2014": "-",  # em dash
        "\u2013": "-",  # en dash
        "\u2192": "->", # right arrow
        "\u2022": "-",  # bullet
        "\u2705": "[OK]",
    }

    def __init__(self, margin_mm: float = 14.0):
        self.margin_mm = margin_mm

    def _clean_text(self, text: str) -> str:
        for old, new in self.REPLACEMENTS.items():
            text = text.replace(old, new)
        text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
        text = re.sub(r"\*(.*?)\*", r"\1", text)
        text = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", text)
        # Keep text safe for built-in Latin-1 core fonts
        return text.encode("latin-1", errors="replace").decode("latin-1").strip()

    def _write_line(self, pdf: FPDF, text: str, font_style: str = "", font_size: float = 9.5, line_h: float = 5.0):
        clean = self._clean_text(text)
        if not clean:
            return
        pdf.set_font("Helvetica", style=font_style, size=font_size)
        # Always reset X to left margin so w=0 has the full printable width
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(w=0, h=line_h, text=clean)

    def build(self, markdown_text: str, output_pdf_path: str) -> str:
        output_dir = os.path.dirname(output_pdf_path)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)

        pdf = FPDF(format="A4")
        pdf.set_margins(left=self.margin_mm, top=self.margin_mm, right=self.margin_mm)
        pdf.set_auto_page_break(auto=True, margin=self.margin_mm)
        pdf.add_page()

        for raw_line in markdown_text.splitlines():
            line = raw_line.strip()
            if not line or line == "---":
                pdf.ln(2)
                continue

            if line.startswith("### "):
                pdf.ln(1.5)
                self._write_line(pdf, line[4:], font_style="B", font_size=10.5, line_h=5.5)
            elif line.startswith("## "):
                pdf.ln(2.5)
                self._write_line(pdf, line[3:], font_style="B", font_size=12.0, line_h=6.5)
            elif line.startswith("# "):
                pdf.ln(3)
                self._write_line(pdf, line[2:], font_style="B", font_size=14.0, line_h=7.5)
            elif line.startswith(("- ", "* ")):
                self._write_line(pdf, f"- {line[2:]}", font_style="", font_size=9.5, line_h=5.0)
            elif line.startswith("|") and set(line.replace("|", "").strip()) <= set("-: "):
                continue
            elif line.startswith("|"):
                cells = [c.strip() for c in line.strip("|").split("|")]
                self._write_line(pdf, " | ".join(cells), font_style="", font_size=9.0, line_h=4.8)
            else:
                self._write_line(pdf, line, font_style="", font_size=9.5, line_h=5.0)

        pdf.output(output_pdf_path)
        return output_pdf_path