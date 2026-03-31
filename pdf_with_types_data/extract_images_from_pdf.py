import fitz
import os


path=r"E:\samples"
file_path=os.path.join(path,'somatosensory.pdf')#pdf_with_images

os.makedirs(os.path.join(path,'images'),exist_ok=True)
output_dir=os.path.join(path,'images')
doc=fitz.open(file_path)

for page_num in range(len(doc)):
    page=doc[page_num]
    images=page.get_images(full=True)

    for img_index,img in enumerate(images):
        # print(img[0])
        xref=img[0]
        print(xref)
        base_image=doc.extract_image(xref)
        print(base_image)
        image_bytes=base_image['image']
        ext=base_image['ext']
        image_name=f"page{page_num+1}_{img_index}.{ext}"


        with open(os.path.join(output_dir,image_name),'wb') as f:
            f.write(image_bytes)







