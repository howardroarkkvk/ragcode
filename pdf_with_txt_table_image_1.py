from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
import pandas as pd
import os
from reportlab.platypus import SimpleDocTemplate, Image
from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter

elements=[]
# Create PDF
path=r"E:\samples"
pdf = SimpleDocTemplate(os.path.join(path,"text_image_table_report_2.pdf"), pagesize=letter)

styles = getSampleStyleSheet()
# elements = []
elements.append(Paragraph("""Developed NLP solution for Anomaly Meter detection using LangGraph framework.
        Experience in AI app development using Azure AI Foundry covering apps with RAG, MCP and Agentic AI solutions.
        Experience in Langchain and LangGraph frameworks.
        Experience in strategies covering chunking, embedding and Vector DB creation.
        Experience in implementation of agentic AI solutions using MCP
        Good understanding on LLM internals covering Data Setup, Model Training and Model Inference.
        Good understanding of Transformer Architecture especially Attention Layer mechanism.
        Good Understanding in Key Fine-tuning techniques like LoRA (Low Rank Adaptation), Quantization.
        Inference Acceleration technique like KV Cache.
        Trained GPT-2 model by copying weights in to a model using pytorch and then performed the training and inference using the model.
        """, styles["Normal"]))

elements.append(PageBreak())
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






table = Table(table_data, repeatRows=1)

# Style
style = TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.grey),
    ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
    ('GRID', (0,0), (-1,-1), 1, colors.black),
])

table.setStyle(style)

elements.append(table)

# pdf.build(elements)
elements.append(PageBreak())


img = Image(os.path.join(path,"table.png"), width=400, height=200)
# pdf.build([img])
elements.append(img)
elements.append(PageBreak())


pdf.build(elements)