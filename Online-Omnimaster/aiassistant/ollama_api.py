# pyrefly: ignore [missing-import]
import ollama
import asyncio
import os

# CANNOT REMEMBER PREVIOUS CONVERSATIONS AS IT GENERATES A NEW ONE FOR EVERY PROMPT
async def generate_response(prompt):
    os.environ['NO_PROXY'] = 'localhost,127.0.0.0,127.0.0.1,127.0.1.1'
    stream = ollama.chat(
        model='llama3',
        messages=[{'role': 'user', 'content': prompt}],
        stream=True,
    )
    
    for chunk in stream:
        yield chunk['message']['content']

"""
Majority of code for the AI assistant was from - https://www.scoutapm.com/blog/building-ai-with-ollama-and-django
"""