from ollama import chat

MODEL = "qwen3.5:4b"

# Start the history with a system instruction so the model knows its rules and language.
messages = [
    {
        "role": "system",
        "content": "You are a helpful local AI assistent. Always respond in English."
    }
]

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Goodbye")
        break

    messages.append({"role": "user", "content": user_input})

    print("response loading ...")
    # Disable thinking for faster answers
    response = chat( model = MODEL, messages = messages, think=False)

    # Extract the message object from the response returned by Ollama.
    assistant_message = response.message

    # Append assistant replies because Ollama's chat API is stateless
    messages.append({"role": "assistant", "content": assistant_message.content})

    print(f"\nAI: {assistant_message.content}\n")