#pip install docling
from docling.document_converter import DocumentConverter
import os
from docling.datamodel.pipeline_options import PdfPipelineOptions
from io import StringIO
import pandas as pd

pipeline_options = PdfPipelineOptions()
pipeline_options.do_ocr = True
pipeline_options.do_table_structure = True


path=r"E:\samples"

file_path=os.path.join(path,'somatosensory.pdf')

os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"
os.environ["HF_HUB_DISABLE_SYMLINKS"] = "1"

os.makedirs(os.path.join(path,'new_images'),exist_ok=True)

images_path=os.path.join(path,'new_images')
converter = DocumentConverter()
doc = converter.convert(file_path)
print(type(doc))


i=0
for element,_ in doc.document.iterate_items():

    if not element.label=='picture' and not element.label=='table':
        print(element.label)
        print(element.text)
        print("---------------------------------------------------")
    if element.label=='table':
        
        table_md=element.export_to_markdown(doc.document)
        print(table_md)
        sio=StringIO(table_md)
        df=pd.read_csv(sio,sep="|",engine='python')
        print("---------------------------------------------------")     
        print("---------------------------------------------------")     
        print(df)
        # print(sio.read())
        print("---------------------------------------------------")        
    # if element.label=='picture':
    #     for child in element.children:
    #         text_item=doc.document.resolve_ref(child)

    #         if hasattr(text_item,'text'):
    #             print(text_item.text)
        # print(element)
        # image=element.get_image(doc.document)
        # image.save(os.path.join(images_path,f'images_{i}.png'))
        # i+=1


