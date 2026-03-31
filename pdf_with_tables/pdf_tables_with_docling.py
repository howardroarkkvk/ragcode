from docling.document_converter import DocumentConverter
import os

path=r"E:\samples"
file_path=os.path.join(path,'clean.pdf')

os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"
os.environ["HF_HUB_DISABLE_SYMLINKS"] = "1"


converter = DocumentConverter()
doc = converter.convert(file_path)

print(doc.document.export_to_markdown())