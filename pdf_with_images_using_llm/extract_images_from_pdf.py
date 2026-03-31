import fitz
import os

path=r"E:\samples"

pdf_path=os.path.join(path,"pdf_with_images.pdf")


doc=fitz.open(pdf_path)
print(doc)

os.makedirs(os.path.join(path,"images"),exist_ok=True)
image_path=os.path.join(path,"images")
for page_num in range(len(doc)):
    page=doc[page_num]

    image_list=page.get_images(full=True)
    print(page)
    print(image_list)

    for img_index,img in enumerate(image_list):
        xref=img[0]
        base_image=doc.extract_image(xref)
        image_bytes=base_image['image']
        print(image_bytes)

        with open(f"{image_path}/{img_index}.png","wb") as f:
            f.write(image_bytes)
