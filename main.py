
from llm_client import ask_gemini


def display_banner():
    print("\n" + "=" * 55)
    print("       ADHOKAI - WEATHER TOOL-CALLING ASSISTANT")
    print("=" * 55)
    print("Ask me about the current weather in any city.")
    print("Examples:")
    print("  - What's the weather in Chennai?")
    print("  - Is it raining in Bengaluru?")
    print("  - What's the temperature in Hyderabad?")
    print("\nType 'help' for commands or 'exit' to quit.")
    print("=" * 55)


def main():
    display_banner()

    while True:
        try:
            user_input = input("\nYou: ").strip()

        except KeyboardInterrupt:
            print("\n\nAssistant: Goodbye! Have a great day.")
            break

        except EOFError:
            print("\nAssistant: Session ended.")
            break

        # Ignore empty messages
        if not user_input:
            continue

        # Handle exit commands
        if user_input.lower() in {"exit", "quit", "bye"}:
            print("\nAssistant: Goodbye! Have a great day.")
            break

        # Handle help command
        if user_input.lower() == "help":
            print("\nAssistant: You can ask me questions about")
            print("current weather, temperature, rain, humidity,")
            print("cloud cover and wind conditions.")
            print("Please include a city name in your question.")
            continue

        # Send the question to Gemini
        try:
            response = ask_gemini(user_input)

            print("\nAssistant:", response)

        except Exception as error:
            print("\nAssistant: Sorry, something went wrong.")
            print("Error:", error)
            print("Please try again later.")

    print("\nWeather Assistant closed.")


if __name__ == "__main__":
    main()
