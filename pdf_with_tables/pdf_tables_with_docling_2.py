#pip install docling
from docling.document_converter import DocumentConverter
import os
from docling.datamodel.pipeline_options import PdfPipelineOptions

pipeline_options = PdfPipelineOptions()
pipeline_options.do_ocr = True
pipeline_options.do_table_structure = True
# pipeline_options.ocr_engine = "easyocr"


path=r"E:\samples"
file_path=os.path.join(path,'Offer of Employment.pdf')

os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"
os.environ["HF_HUB_DISABLE_SYMLINKS"] = "1"


converter = DocumentConverter()
doc = converter.convert(file_path)


print("Pages:", len(doc.pages))
print(doc.document.export_to_markdown())

