
from llm_client import ask_gemini


def main():

    print("=" * 50)
    print("       WEATHER ASSISTANT - LLM TEST")
    print("=" * 50)

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        if not user_input:
            continue

        response = ask_gemini(user_input)

        print("\nAssistant:", response)


if __name__ == "__main__":
    main()
