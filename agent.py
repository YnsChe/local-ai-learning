from ollama import chat, ResponseError
from tools import TOOLS, execute_tool

MODEL = "qwen3.5:4b"

def run_turn(messages, user_input):
    """Processes one user message and return the assistant's answer"""
    # Save this tunr only after all model requests secceed.
    turn_messages = messages.copy()
    turn_messages.append({
        "role": "user",
        "content": user_input  
    })


    try:
        # First request: model answers or pick a tool.
        response = chat(
            model=MODEL,
            messages=turn_messages,
            tools=TOOLS,
            think=False
        )
        turn_messages.append(response.message)

        # Check if the agent should request a tool.
        if response.message.tool_calls:
            for tool_call in response.message.tool_calls:
                name = tool_call.function.name
                arguments = tool_call.function.arguments

                result = execute_tool(name, arguments)
                print(f"[tool] {name} -> {result}")

                turn_messages.append({
                    "role": "tool",
                    "tool_name": name,
                    "content": result
                })

            # Second request: explain the result, no tools needed
            response = chat(
                model=MODEL,
                messages=turn_messages,
                think=False
            )
            turn_messages.append(response.message)


    except ConnectionError:
        return "Cannot connect to Ollama. Make sure Ollama is running"
    except ResponseError as exc:
        return f"Ollama request failed: {exc}"
    except Exception as exc:
        # Last-resort protection; show the error instead of hiding it.
        return f"Unexpected error ({type(exc).__name__}): {exc}"

    # Replace the original history only after a successful turn.
    messages[:] = turn_messages

    # Avoid printing 'None' or an empty answer.
    content = response.message.content or ""
    return content.strip() or "The model returned no text response."