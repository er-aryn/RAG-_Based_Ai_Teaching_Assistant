import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib
import requests


def create_embedding(text_list):

    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()['embeddings']    
    return embedding

def inference(prompt):
    r = requests.post("http://localhost:11434/api/generate", json={
        "model": "qwen2.5:3b",
        "prompt": prompt,
        "stream":False
    })
    response = r.json()
    print(response)
    return response

df=joblib.load('embeddings.joblib') 



incoming_query = input("Ask a Question: ")
question_embedding = create_embedding([incoming_query])[0]

similarities = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()
# print(similarities)
print(similarities.argsort())
top_results = 3
max_indx = similarities.argsort()[::-1][0:top_results]
# print(max_indx)
new_df = df.loc[max_indx]
# print(new_df[["title","number","text"]])

Prompt = f'''I am teaching a course using sigma web development course. Here are video subtitle chunks containing video title, video number, start time in seconds, end time in seconds , the text at that time:

{new_df[["title","number","text","start","end"]].to_json(orient="records")}
-----------------------------
"{incoming_query}"
User asked this question related to the video chunks, you have to answer in human way (dont mention the abiuve format it just for you )where and how much content taught in which video (in which video and at what timestamp) and guide the user to go that particular video. if user ask unrelated qustion, tell him that you can only answer question related to this course

'''
with open("prompt.txt","w") as f:
    f.write(Prompt)

response = inference(Prompt)["response"]
print(response)

with open("response.txt","w") as f:
    f.write(response)