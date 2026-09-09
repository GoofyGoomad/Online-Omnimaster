# pyrefly: ignore [missing-import]
import ollama
import asyncio
import os

# CANNOT REMEMBER PREVIOUS CONVERSATIONS AS IT GENERATES A NEW MESSAGE FOR EVERY PROMPT
# Generate AI response for user
def generate_response(prompt):
    stream = ollama.chat(
        model='llama3',
        messages=[{'role': 'user', 'content': prompt}],
        stream=True,
    )
    for chunk in stream:
        # Only send AI response's text
        yield chunk['message']['content']

# Majority of code for the AI assistant was from - https://www.scoutapm.com/blog/building-ai-with-ollama-and-django