from agent import run_turn

def main():
    # Start the history with a system instruction so the model knows its rules and language.
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful local AI assistent."
                "Always respond in English."
                "When asked for the current time, use get_current_time."

            )
        }
    ]

    print("Welcome to your local Assistant, how can i help you today?")
    print("Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        # ignore empty input instead of sending it to the model.
        if not user_input:
            continue    

        print("Response loading ...")
        answer = run_turn(messages, user_input)
        print(f"\nAI: {answer}\n")

# Starts only when runnin: python main.py
if __name__ == "__main__":
    main()