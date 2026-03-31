from unstructured.partition.pdf import partition_pdf
import os
import pandas as pd

path=r"E:\samples"

elements=partition_pdf(os.path.join(path,'sample-tables.pdf'),check_extractable=True,languages=['eng'],strategy='hi_res')

tables=[el  for el in elements if el.category=="Table"]
# print(tables)
for table in tables:
    rows=table.text.strip().split('\n')
    print(rows)
    header=rows[0].split()
    data=[row.split() for row in rows[1:]]
    df=pd.DataFrame(data,columns=header)
    markdown=df.to_markdown()
    print(markdown)

    

