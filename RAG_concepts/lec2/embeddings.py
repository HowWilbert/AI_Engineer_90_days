import os
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import numpy as np
load_dotenv()

model = SentenceTransformer('all-MiniLM-L6-v2')

t1 = "Ishank got placement in Accenture"
t2 = "Ansh got placement in SimpliSmart"

e1 = model.encode(t1)
e2 = model.encode(t2)

def cosine_similarity(a,b):
    return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))

similarity = cosine_similarity(e1,e2)

print(f"Cosine similarity between the two sentences is: {similarity}")
# print(f"embedding of sentence 1 is: {e1}")
# print(f"embedding of sentence 2 is: {e2}")