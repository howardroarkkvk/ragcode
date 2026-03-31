import deepdoctection as dd
import os

path=r"E:\samples"
file_path=os.path.join(path,'clean.pdf')
print(file_path)

analyzer=dd.get_dd_analyzer()

doc=analyzer.analyze(path=file_path)
doc.reset_state()

for page in doc:
    tables=page.tables
    for table in tables:
        df=table.csv
        print(df)

