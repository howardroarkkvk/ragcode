import pytesseract
from PIL import Image
import os


path=r"E:\samples"
images_path=os.path.join(path,'images_1303')

for img in os.listdir(images_path):
    text=pytesseract.image_to_string(Image.open(os.path.join(images_path,img)))
    print(img)
    print(text)
    print("----------------")