from openai import OpenAI
from pathlib import Path


# client=OpenAI()


path=r"E:\samples\images"
for file in Path(path).glob("**/*.txt"):
    print(file)
    with open(file,'r') as f:
        text=f.read()
        print(text)
    #     prompt=f"""
    #     Extract the meaning and key insights from the following content
    #     {text}

    #     Return a strcutured summary
    #     """

