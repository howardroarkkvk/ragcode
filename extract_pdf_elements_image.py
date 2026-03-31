import fitz
import os
import pytesseract
from PIL import Image
import io

path=r"E:\samples"
pdf_path=os.path.join(path,"text_image_table_report_2.pdf")
doc=fitz.open(pdf_path)

for page_num in range(len(doc)):
    page=doc[page_num]
    images=page.get_images()
    print(page)
    print(images)

    for img_index,img in enumerate(images):
        xref=img[0]
        print(xref)
        base_image=doc.extract_image(xref)
        # print(base_image)
        image_bytes=base_image['image']
        image=Image.open(io.BytesIO(image_bytes))
        # print(image)
        text=pytesseract.image_to_string(image)
        print(text)