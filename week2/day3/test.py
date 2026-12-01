import os
from dotenv import load_dotenv
from groq import Groq

# env variables loaded
load_dotenv()

# resiter asa a client

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# model configuration

model = "openai/gpt-oss-120b"

sys_propmt = """You are a helpful assistant"""

sys_message = {"role": "system", "content": sys_propmt}

user_prompt = "who is virat kohli"
message = {"role": "user", "content": user_prompt}

messages = [sys_message, message]

response = client.chat.completions.create( model = model, messages = messages)

print(response.choices[0].message.content)