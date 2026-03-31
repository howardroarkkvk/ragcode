import pdfplumber
import pandas as pd
import os

tables_data = []
path=r"E:\samples"

with pdfplumber.open(os.path.join(path,"text_image_table_report_2.pdf")) as pdf:
    for page_num, page in enumerate(pdf.pages):
        tables = page.extract_tables()

        for table in tables:
            # print(table)
            df = pd.DataFrame(table[1:], columns=table[0])
            tables_data.append(df)
            # print(tables_data)
            print(f"Table from page {page_num+1}")
            print(df)

print(df.values.tolist())
print(df.columns.tolist())
list_of_dicts=[]
cols_list=df.columns.tolist()
for row_list in df.values.tolist():
    dict_table={}
    dict_table['table_name']='first_table'
    for i in range(len(row_list)):
        dict_table[cols_list[i]]=row_list[i]
    list_of_dicts.append(dict_table)

print(list_of_dicts)

