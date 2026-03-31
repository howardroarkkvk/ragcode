from reportlab.platypus import SimpleDocTemplate, Image
import os

path=r"E:\samples"
pdf = SimpleDocTemplate(os.path.join(path,"image_example.pdf"))

img = Image(os.path.join(path,"table.png"), width=400, height=200)

pdf.build([img])