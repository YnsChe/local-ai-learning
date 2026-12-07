from ollama import chat
from datetime import datetime

MODEL = "qwen3.5:4b"

def get_current_time():
    return datetime.now().strftime("%H:%M:%S")

TOOLS = [
    {
        "type": "funciton",
        "function": {
            "name": "get_current_time",
            "description": "Get the current time from the user's computer.",
            "parameters": {
                "type": "object",
                "propreties": {},
                "required": []
            }
        }
    }
]

# Start the history with a system instruction so the model knows its rules and language.
messages = [
    {
        "role": "system",
        "content": "You are a helpful local AI assistent. Always respond in English."
    }
]

print("Welcome to your local Assistant, how can i help you today?")


while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Goodbye")
        break

    messages.append({"role": "user", "content": user_input})

    print("response loading ...")
    # First Request, Model answers or request a tool.
    response = chat( model=MODEL, messages=messages,tools=TOOLS, think=False)

    messages.append(response.message)
    if response.message.tool_calls:
        for tool_call in response.message.tool_calls:
            name = tool_call.function.name
            arguments = tool_call.function.arguments

            if name != "get_current_time":
                result = f"Error: Unknown Tool '{name}'."
            elif arguments:
                result = f"Error: the requested tool takes no arguments"
            else:
                result = get_current_time()

            # Debug
            print(f"[tool] {name} -> {result}")

            messages.append({"role": "tool", "tool_name": name, "content": result})

        # Second Request --> explain tool result
        response = chat (model=MODEL, messages=messages) 

        messages.append(response.message)

    print(f"\nAI: {response.message.content}\n")