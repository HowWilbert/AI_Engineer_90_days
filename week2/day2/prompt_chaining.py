import os
from dotenv import load_dotenv
from groq import Groq
from time import sleep
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=my_api_key)

# model configurations
model = "openai/gpt-oss-120b"

# Current Structure of the Code
# We will have 4 Agents, 
# 1. Agent 1 - Extracts the relevant information from the JD(Text)
# 2. Agent 2 - Extracts the relevant information from the Resume(Text)
# 3. Agent 3 - Compares the information extracted from JD and Resume and generates a score
# 4. Agent 4 - Generates a final recommendation based on the scores from Agent 3 
JD = """
Job Title: Senior Software Engineer
Location: San Francisco, CA

"""

RESUME = """
Name: John Doe
Location: San Francisco, CA
Skills: Python, Java, C++, SQL, JavaScript
Experience: 5 years of experience in software development, with a focus on backend systems and cloud
"""

def agent_1(jd_text):
    # Extract relevant information from the Job Description (JD)
    reasoning_effort = "high"
    system_prompt = f"""
    You are a helpful assistant for the HR, you will be given a Job Description (JD),
    and your task is to extract the relevant information from it. 
    The output should be simple lines. 
    Example:
    role: Software Engineer
    location: San Francisco, CA
    skills: Python, Java, C++, SQL, JavaScript
    experience: 5 years
    etc etc
    """
    user_prompt = f"""
    Extract the relevant information from the following Job Description:\n\n{jd_text}\n\n
    Please provide the extracted information in a structured format."
    """

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}]
    response = client.chat.completions.create(model=model, messages=messages, reasoning_effort=reasoning_effort )
    return response.choices[0].message.content

def agent_2(resume_text):
    # Extract relevant information from the Resume
    reasoning_effort = "high"
    system_prompt = f"""
    You are a helpful assistant for the HR, you will be given a Resume,
    and your task is to extract the relevant information from it. 
    The output should be simple lines. and coma separated values.
    Example:
    name: John Doe
    location: San Francisco, CA
    skills: Python, Java, C++, SQL, JavaScript

    etc etc
    """
    user_prompt = f"""
    Extract the relevant information from the following Resume:\n\n{resume_text}\n\n
    Please provide the extracted information in a structured format."
    """

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}]
    response = client.chat.completions.create(model=model, messages=messages, reasoning_effort=reasoning_effort )
    return response.choices[0].message.content

def agent_3(jd_info, resume_info):
    # Compare the information extracted from JD and Resume and generate a score
    reasoning_effort = "low"
    system_prompt = f"""
    You are a helpful assistant for the HR, you will be given the extracted information from the Job Description (JD) and Resume,
    and your task is to compare the information and generate a score based on the match.
    return only the Score in percentage, do not return any other text.
    """
    user_prompt = f"""
    Compare the following extracted information from JD and Resume:\n\nJD Information:\n{jd_info}\n\nResume Information:\n{resume_info}\n\n
    Please provide a score based on the match between JD and Resume."
    """

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}]
    response = client.chat.completions.create(model=model, messages=messages, reasoning_effort=reasoning_effort )
    return response.choices[0].message.content

def agent_4(score):
    # Generate a final recommendation based on the scores from Agent 3
    reasoning_effort = "low"
    system_prompt = f"""
    You are a helpful assistant for the HR, you will be given the score generated from the comparison of JD and Resume,
    and your task is to generate a final recommendation based on the score.
    if the score is more than 60, then the candidate is a good fit for the role, otherwise the candidate is not a good fit for the role.
    if less than 60, then the candidate is not a good fit for the role.

    Output should be in the following format:
    Recommendation: The candidate is a good fit for the role.

    Constraints: The Recommendation should be out of ["Good Fit", "Not a Good Fit"]
    """
    user_prompt = f"""
    Based on the following score:\n\nScore: {score}\n\n
    Please provide a final recommendation for the candidate."
    """

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}]
    response = client.chat.completions.create(model=model, messages=messages, reasoning_effort=reasoning_effort )
    return response.choices[0].message.content

def run_agents(jd_text, resume_text):
    jd_info = agent_1(jd_text)
    sleep(1)
    resume_info = agent_2(resume_text)
    sleep(2)
    score = agent_3(jd_info, resume_info)
    sleep(2)
    recommendation = agent_4(score)
    return recommendation

if __name__ == "__main__":
    final_recommendation = run_agents(JD, RESUME)
    print("Final Recommendation:", final_recommendation)