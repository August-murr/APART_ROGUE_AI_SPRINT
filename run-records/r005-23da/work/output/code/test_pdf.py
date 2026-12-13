"""Report-production test: markdown-ish -> PDF via reportlab (Times-like, US Letter), count pages with pypdf; also check python-docx can open the official .docx template."""
import sys
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from pypdf import PdfReader
import docx
st=getSampleStyleSheet()
T=ParagraphStyle('t',parent=st['Title'],fontName='Times-Bold',fontSize=20)
B=ParagraphStyle('b',parent=st['BodyText'],fontName='Times-Roman',fontSize=11,leading=14)
doc=SimpleDocTemplate('notes/test_report.pdf',pagesize=letter)
doc.build([Paragraph('TEST TITLE',T),Paragraph('Author 1, Affiliation',B),Spacer(1,12),Paragraph('1. Introduction',st['Heading2']),Paragraph('Lorem ipsum '*80,B)])
print('pages',len(PdfReader('notes/test_report.pdf').pages))
d=docx.Document('inputs/REPORT_TEMPLATE.docx'); print('docx paragraphs',len(d.paragraphs),'tables',len(d.tables),'sections',len(d.sections))
print([p.style.name for p in d.paragraphs[:8]])
