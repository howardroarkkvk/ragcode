from doctr.io import DocumentFile
from doctr.models import ocr_predictor
import os


path=r"E:\samples"
images_path=os.path.join(path,'images')


model=ocr_predictor(pretrained=True)
for image in os.listdir(images_path):
    print(os.path.join(images_path,image))
    doc=DocumentFile.from_images(os.path.join(images_path,image))
    result=model(doc)
    print(result.render())
    