# pyrefly: ignore [missing-import]
import ollama

# CANNOT REMEMBER PREVIOUS CONVERSATIONS AS IT GENERATES A NEW ONE FOR EVERY PROMPT
def generate_response(prompt):
    
    stream = ollama.chat(
        model='llama3',
        messages=[{'role': 'user', 'content': prompt}], #+ str(messages)}],
        stream=True,
    )
    
    for chunk in stream:
        yield chunk['message']['content']

"""
Majority of code for the AI assistant was from - https://www.scoutapm.com/blog/building-ai-with-ollama-and-django
"""