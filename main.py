# Example to see if the python file can talk to ollama.
from ollama import chat

response = chat(
    model="qwen3.5:4b",
    messages=[
        {
            "role": "user",
            "content": "Explain what an AI agent is in 3 sentences."
        }
    ]
)

print(response.message.content)