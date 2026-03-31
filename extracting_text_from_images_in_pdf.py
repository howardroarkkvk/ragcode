from pdf2image import convert_from_path
import pytesseract
import os

path=r"E:\samples"
images = convert_from_path(os.path.join(path,'pdf_with_images.pdf'))

for i, image in enumerate(images):
    text = pytesseract.image_to_string(image)

    print(f"Page {i+1}")
    print(text)