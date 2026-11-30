import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)

model = 'openai/gpt-oss-120b'

knowledge_base = {
    "age" : "age of ansh bire is 22",
    "net worth" : "Ansh bire net worth is 1 million dollars currently"
}

def retrieve_from_knowledge_base(question):
    question = question.lower()
    if "age" in question:
        return knowledge_base["age"]
    elif "net worth" in question:
        return knowledge_base["net worth"]
    else:
        return "I don't have information on that."
def ask_llm(question):
    context = retrieve_from_knowledge_base(question)
    sys_prompt = f"""Answer in one line, and you have to answer based on the context provided. The context is: "{context}" , if the question is general then answer accordingly"""

    sys_message = {"role": "system", "content": sys_prompt}

    user_message = {"role": "user", "content": question}

    messages = [sys_message, user_message]
    response = client.chat.completions.create( model = model, messages=messages) 

    return response.choices[0].message.content

question = "What is the table of 2 till multpulication factor 10"
print(ask_llm(question))