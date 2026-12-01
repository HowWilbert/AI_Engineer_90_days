""" 
The Workflow of the Full RAG pipeline is as follows:
1. The Knowledge base is embeded.
2. Then the question is embeded as well. 
3. To find the context for the question, we calculate the cosine similarity between the question embedding and, 
    the knowledge base embeddings. 
4. the Context is sent to the LLM along with the question to get the answer.
"""
import os
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import numpy as np
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

model = SentenceTransformer('all-MiniLM-L6-v2')
groqmodel = "openai/gpt-oss-120b"

def cosine_similarity(a,b):
    '''
    Calculate the cosine similarity between two vectors.
    '''
    return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))

def ask_llm(question,context):
    system_prompt = f"""You are a helpful assistant.
    You are given the following context: {context}
    Answer the question based on the context provided. If the answer is not present in the context, respond with "I don't know". 
    The answer should be in a concise and clear manner."""

    message = {"role": "user", "content": question}
    sys_message = {"role": "system", "content": system_prompt}
    messages = [sys_message, message]

    response = client.chat.completions.create(model=groqmodel, messages=messages, reasoning_effort="high")
    return response.choices[0].message.content

def best_context(question_embedding, documents_embeddings):
    '''
    Find the best context from the knowledge base based on the cosine similarity between the question embedding and
    the document embeddings.
    '''
    similarities = [cosine_similarity(question_embedding, doc_embedding) for doc_embedding in documents_embeddings]
    best_idx = np.argmax(similarities)
    return knowledge_base[best_idx]

knowledge_base = [ 
    "Ansh and Ishank both work in the IT industry.",
    "Ishank got placement in Accenture",
    "Ansh got placement in SimpliSmart",
    "Ishank is a Forward Deployed engineer",
    "Ansh is a data scientist",
    "Ishank is a good Basketball player",
    "Ansh is a good problem solver",
    "Ishank is a good communicator",
    "Ansh is the current coordinator of the table tennis club at IIITDMJ",
    "Ishank is a good mentor",
    "Ansh is a good table tennis player",
]

question = "who is a data scientist?"

documents_embeddings = [model.encode(doc) for doc in knowledge_base]
question_embedding = model.encode(question)

context = best_context(question_embedding, documents_embeddings)
answer = ask_llm(question, context)

print("----------- Answer -----------")
print(answer)





