import os
from reportlab.platypus import SimpleDocTemplate,Image,PageBreak


folder = r'E:\samples\images'
output_path=r'E:\samples'
file_name="pdf_with_images.pdf"

image_paths=[os.path.join(folder,f) for f in os.listdir(folder) if f.endswith(('.png','.jpeg','.jpg'))]
pdf=SimpleDocTemplate(os.path.join(output_path,file_name))
elements=[]
for path in image_paths:
    elements.append(Image(path,width=400,height=300))
    elements.append(PageBreak())

pdf.build(elements)

    