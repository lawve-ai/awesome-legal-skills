#!/usr/bin/env python3
"""Generate tiny sample sources for the smoke test.

Everything here is invented: the expert, the report and both "authorities" are
fictitious and exist only to exercise the tool.

The expert report is written as .docx when python-docx and LibreOffice are both
available (so the Office-to-PDF path is exercised), otherwise as a PDF.
"""
import os
import sys

import fitz  # PyMuPDF

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
from bundle_builder import find_soffice  # noqa: E402

SRC = os.path.join(HERE, "sources")
AUTH = os.path.join(HERE, "auth_sources")
os.makedirs(SRC, exist_ok=True)
os.makedirs(AUTH, exist_ok=True)

REPORT_TITLE = "Report of Dr A. Expert (fictitious sample)"
REPORT = [
    "1. I have been instructed to report on the conditions of detention and the "
    "position of the requested person.",
    "2. The applicant has to date served fourteen months of the sentence imposed "
    "by the requesting court.",
    "3. In my opinion the prison conditions in the relevant facility fall below "
    "the minimum standard required by Article 3 of the Convention, in particular "
    "as regards personal space and access to healthcare.",
    "4. The detainee is provided with approximately 2.5 square metres of personal "
    "space, which is materially below the three square metre threshold.",
]


def text_pdf(path: str, text: str) -> None:
    pdf = fitz.open()
    page = pdf.new_page()
    page.insert_textbox(fitz.Rect(60, 70, 535, 760), text, fontsize=12,
                        fontname="times-roman")
    pdf.save(path)
    pdf.close()


# 1) The "expert report".
for stale in ("expert_report.docx", "expert_report.pdf"):
    if os.path.exists(os.path.join(SRC, stale)):
        os.remove(os.path.join(SRC, stale))
try:
    from docx import Document
    if not find_soffice():
        raise ImportError("no LibreOffice")
    doc = Document()
    doc.add_heading(REPORT_TITLE, level=1)
    for para in REPORT:
        doc.add_paragraph(para)
    doc.save(os.path.join(SRC, "expert_report.docx"))
except ImportError:
    text_pdf(os.path.join(SRC, "expert_report.pdf"),
             REPORT_TITLE + "\n\n" + "\n\n".join(REPORT))

# 2) An "authority extract" in the record bundle (native PDF, real text layer).
text_pdf(os.path.join(SRC, "authority_extract.pdf"), (
    "EXAMPLE v REQUESTING STATE (fictitious sample authority)\n\n"
    "18.  The principle is that credit for time already served operates as a "
    "bright line, and such periods are to be subsumed within the overall "
    "assessment of proportionality under Article 8.\n\n"
    "19.  Where the requested person has spent a substantial period on qualifying "
    "remand, that period must be brought into account by the court."
))

# 3) A separate AUTHORITIES bundle source (for the optional third pane).
text_pdf(os.path.join(AUTH, "specimen_extract.pdf"), (
    "SPECIMEN v DISTRICT COURT OF NOWHERE (fictitious sample authority)\n\n"
    "43.  Article 8 claims will only succeed where the consequences of "
    "extradition for family life are exceptionally severe, and the structured "
    "balancing exercise remains the route by which severity is assessed.\n\n"
    "44.  Nothing in this judgment displaces the established approach to the "
    "weighing of the public interest in extradition."
))

print("Wrote sample sources to", SRC, "and", AUTH)
