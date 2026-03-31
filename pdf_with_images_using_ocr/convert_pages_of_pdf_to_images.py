from pdf2image import convert_from_path
import os


path=r"E:\samples"
file_path=os.path.join(path,'somatosensory.pdf')

os.makedirs(os.path.join(path,'images_1303'),exist_ok=True)
output_dir=os.path.join(path,'images_1303')


images=convert_from_path(file_path)
for i , img in enumerate(images):
    path=os.path.join(output_dir,f'page_{i+1}.png')
    img.save(path,"PNG")

