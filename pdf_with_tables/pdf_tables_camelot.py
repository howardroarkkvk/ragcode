import camelot
import os

path=r"E:\samples"
tables=camelot.read_pdf(os.path.join(path,'sample-tables.pdf'),pages='all',flavor='lattice')

print(f'total tables :', tables.n)

for i,table in enumerate(tables):
    df=table.df
    print(f'\n Table {i}')
    print(df)
    for _,row in df.iterrows():
        print(row)
        # print(row[0])

    
    
    
    # markdown=df.to_markdown()
    # print(markdown)