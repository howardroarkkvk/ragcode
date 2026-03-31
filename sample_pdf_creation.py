from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os


path=r"E:\samples"
c = canvas.Canvas(os.path.join(path,"sample.pdf"), pagesize=letter)

c.drawString(100, 750, "Enterprise AI Adoption Report")

c.drawString(100, 720, "AI adoption is increasing across industries.")

c.save()