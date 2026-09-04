# pyrefly: ignore [missing-import]
import ollama

def generate_response(prompt):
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