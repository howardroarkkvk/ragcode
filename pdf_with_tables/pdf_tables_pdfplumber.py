import pdfplumber
import pandas as pd
import os
import tabulate

tables_data = []
path=r"E:\samples"

with pdfplumber.open(os.path.join(path,"sample-tables.pdf")) as pdf:
    for page_num, page in enumerate(pdf.pages):
        tables = page.extract_tables()

        for idx,table in enumerate(tables):
            # print(table)
            df = pd.DataFrame(table[1:], columns=table[0])
            tables_data.append(df)
            # print(tables_data)
            print(f"Table-{idx+1} from page {page_num+1}")
            print(df)
            print('mark down format is -')
            print(df.to_markdown())
            print('--------------------------------------------')
        print('************************************************')

# print(df.values.tolist())
# print(df.columns.tolist())
# list_of_dicts=[]
# cols_list=df.columns.tolist()
# for row_list in df.values.tolist():
#     dict_table={}
#     dict_table['table_name']='first_table'
#     for i in range(len(row_list)):
#         dict_table[cols_list[i]]=row_list[i]
#     list_of_dicts.append(dict_table)

# print(list_of_dicts)

