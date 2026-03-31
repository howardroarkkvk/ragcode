from reportlab.platypus import SimpleDocTemplate, Table
import os

data = [
    ["Industry", "Adoption Rate"],
    ["Banking", "78%"],
    ["Healthcare", "65%"],
    ["Retail", "59%"]
]

path=r"E:\samples"
pdf = SimpleDocTemplate(os.path.join(path,"table_example.pdf"))

table = Table(data)

elements = [table]

pdf.build(elements)