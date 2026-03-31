from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
import pandas as pd
import os

# Create sample large dataset
# print(range(1,20))
# for i in range(1,20):
#     print(i)
data = {
    "Customer_ID": range(1, 20),
    "Customer_Name": [f"Customer_{i}" for i in range(1, 20)],
    "City": ["New York"] * 19,
    "Purchase_Amount": [round(1000 + i * 2.5, 2) for i in range(1, 20)]
}

df = pd.DataFrame(data)

# print(df)
# Convert dataframe to list format
table_data = [df.columns.tolist()] + df.values.tolist()

print(table_data)

# Create PDF
path=r"E:\samples"
pdf = SimpleDocTemplate(os.path.join(path,"large_table_report.pdf"), pagesize=letter)

table = Table(table_data, repeatRows=1)

# Style
style = TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.grey),
    ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
    ('GRID', (0,0), (-1,-1), 1, colors.black),
])

table.setStyle(style)

elements = [table]

pdf.build(elements)

print("PDF created successfully")