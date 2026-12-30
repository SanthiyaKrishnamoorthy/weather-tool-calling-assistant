
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from weather_tool import get_weather


# --------------------------------------------------
# 1. Load environment variables
# --------------------------------------------------

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")


# --------------------------------------------------
# 2. Initialize Gemini client
# --------------------------------------------------

client = genai.Client(api_key=API_KEY)


# --------------------------------------------------
# 3. Declare the weather function for Gemini
# --------------------------------------------------

weather_function = types.FunctionDeclaration(
    name="get_weather",
    description=(
        "Retrieve actual current weather information "
        "for a specified city. Use this function whenever "
        "the user asks about current weather, temperature, "
        "rain, humidity, wind or weather conditions."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": (
                    "The name of the city for which "
                    "the user wants current weather information."
                )
            }
        },
        "required": ["city"]
    }
)

weather_tool = types.Tool(
    function_declarations=[weather_function]
)


# --------------------------------------------------
# 4. Configure Gemini behavior
# --------------------------------------------------

generation_config = types.GenerateContentConfig(
    tools=[weather_tool],
    system_instruction=(
        "You are a helpful weather assistant. "
        "Use the get_weather function to retrieve actual "
        "weather information whenever the user asks about "
        "current weather. Never invent weather information. "
        "If the user does not specify a city, ask them for it. "
        "Use the returned tool data to formulate your answer. "
        "If the weather tool returns an error, explain that "
        "the weather information could not be retrieved."
    ),
    temperature=0.2
)


# --------------------------------------------------
# 5. Process user query and execute tool calls
# --------------------------------------------------

def ask_gemini(user_message: str) -> str:
    """
    Send a user query to Gemini.

    Gemini decides whether to invoke the weather tool.
    Python executes the requested function and sends
    the result back to Gemini.
    """

    if not isinstance(user_message, str) or not user_message.strip():
        return "Please enter a valid question."

    user_content = types.Content(
        role="user",
        parts=[types.Part.from_text(text=user_message)]
    )

    try:

        # STEP 1: Send the user's question to Gemini.

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=[user_content],
            config=generation_config
        )

        # STEP 2: Check whether Gemini requested a function.

        function_calls = response.function_calls

        if not function_calls:
            return response.text or "I couldn't generate a response."

        # STEP 3: Execute each requested function.

        function_response_parts = []

        for function_call in function_calls:

            if function_call.name != "get_weather":
                continue

            print(
                f"\n[TOOL CALL] {function_call.name}"
                f"({function_call.args})"
            )

            try:
                arguments = function_call.args or {}
                city = arguments.get("city")

                if not isinstance(city, str) or not city.strip():
                    raise ValueError("A valid city name is required.")

                weather_data = get_weather(city)

                tool_result = {
                    "success": True,
                    "data": weather_data
                }

            except Exception as error:

                tool_result = {
                    "success": False,
                    "error": str(error)
                }

            # STEP 4: Prepare the tool response.

            function_response_parts.append(
                types.Part.from_function_response(
                    name=function_call.name,
                    response=tool_result
                )
            )

        if not function_response_parts:
            return "I couldn't execute the requested tool."

        # STEP 5: Send the original function call and
        # its result back to Gemini.

        function_response_content = types.Content(
            role="user",
            parts=function_response_parts
        )

        final_response = client.models.generate_content(
            model=MODEL_NAME,
            contents=[
                user_content,
                response.candidates[0].content,
                function_response_content
            ],
            config=generation_config
        )

        # STEP 6: Return Gemini's natural-language answer.

        return final_response.text or (
            "I retrieved the weather information, "
            "but couldn't generate a final response."
        )

    except Exception as error:

        print(f"\n[LLM ERROR] {type(error).__name__}: {error}")

        return (
            "Sorry, I encountered a problem while "
            "processing your request. Please try again."
        )
