import fitz
import pytesseract
from PIL import Image
import io
import os

path=r"E:\samples"
pdf_path = os.path.join(path,"pdf_with_images.pdf")

doc = fitz.open(pdf_path)

for page_num in range(len(doc)):
    page = doc[page_num]
    images = page.get_images()

    for img_index, img in enumerate(images):
        xref = img[0]

        base_image = doc.extract_image(xref)
        image_bytes = base_image["image"]

        image = Image.open(io.BytesIO(image_bytes))

        # OCR
        text = pytesseract.image_to_string(image)

        print(f"Page {page_num+1}, Image {img_index+1}")
        print(text)