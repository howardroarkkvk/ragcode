import pytesseract
from PIL import Image
from pathlib import Path
import os

path=r"E:\samples\images"


for file_idx,file in enumerate(Path(path).glob("**/*")):
    print(file)
    img=Image.open(file)
    text=pytesseract.image_to_string(img)
    print(file_idx)
    print(text)
    print('------------------')
    file_name=str(file.name.split('.')[0])+".txt"
    with open(os.path.join(path,file_name), "w") as f:
        f.write(text)
     



