import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

#model configurations
model = "openai/gpt-oss-120b"
reasoning_effort = "high"

# System Message

System_Prompt = """You are to return a poem everythime any question comes up to you, 
the maximum number of words a poem can have is 200 words, 
the poem should be in a structured format, and it should be in a rhyming format ( Don't Mention the Rhyme). 
The poem should be about the topic provided by the user. 
The poem should be in a positive tone, and it should be creative and unique. 
The poem should not contain any offensive or inappropriate content. 
The poem should be in English language."""

sys_message = {"role": "system", "content": System_Prompt}
# user message 
message = {"role": "user", "content": "Write a poem about the beauty of nature."}

messages = [sys_message, message]

# output for streaming
stream = client.chat.completions.create(model=model, messages=messages, 
                            reasoning_effort=reasoning_effort, stream=True)

for chunk in stream:
    content = chunk.choices[0].delta.content
    if content:
        print(content,end="",flush=True)
