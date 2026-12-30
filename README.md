
# Weather Tool-Calling Assistant

A natural-language weather assistant built using Python, Google's Gemini API, and the Open-Meteo Weather API.

The application allows users to ask weather-related questions in natural language. Gemini determines when current weather information is required, invokes the appropriate Python function, retrieves real-time weather data from Open-Meteo, and generates a human-readable response.

## Features

- Natural-language interaction with users.
- Gemini-powered function calling.
- Real-time weather information using Open-Meteo.
- City geocoding to identify geographical coordinates.
- Current weather information, including:
  - Temperature
  - Feels-like temperature
  - Weather conditions
  - Relative humidity
  - Rain and precipitation
  - Cloud cover
  - Wind speed and direction
- Handles invalid city names and API errors.
- Interactive command-line interface.
- Supports general conversations without unnecessarily invoking the weather tool.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Google Gemini API | Natural-language understanding and function calling |
| Google Gen AI SDK | Gemini API integration |
| Open-Meteo API | Weather data retrieval |
| Requests | HTTP API communication |
| python-dotenv | Environment variable management |

## Project Architecture

```text
weather-tool-calling-assistant/
│
├── main.py              # Main command-line application
├── llm_client.py        # Gemini integration and function calling
├── weather_tool.py      # Weather API integration
│
├── test.py              # Gemini connectivity test
├── test_weather.py      # Weather API test
├── test_llm.py          # LLM function-calling test
│
├── .env                 # API credentials (not committed)
├── .gitignore           # Git ignored files
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

### How It Works

1. The user enters a natural-language question through the command-line interface.
2. The question is passed to the Gemini model.
3. Gemini determines whether the request requires current weather information.
4. If weather information is needed, Gemini invokes the `get_weather()` function.
5. The weather function uses the Open-Meteo Geocoding API to identify the requested city.
6. The Open-Meteo Forecast API retrieves current weather information.
7. The retrieved data is returned to Gemini as a function response.
8. Gemini generates a natural-language answer for the user.

If the question does not require weather information, Gemini can respond directly without invoking the weather function.

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/weather-tool-calling-assistant.git

cd weather-tool-calling-assistant
```

### 2. Create a virtual environment

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_supported_gemini_model
```

Replace the placeholder values with your Google Gemini API credentials and configured model.

Obtain an API key from:

https://aistudio.google.com/apikey

**Important:** Never commit your `.env` file or expose your API key publicly.

## Running the Application

Start the weather assistant:

```bash
python main.py
```

Example interaction:

```text
=======================================================
       ADHOKAI - WEATHER TOOL-CALLING ASSISTANT
=======================================================

You: Is it raining in Bengaluru?

[TOOL CALL] get_weather({'city': 'Bengaluru'})

Assistant: No, it is currently not raining in Bengaluru.
The weather is overcast with a temperature of around
28.8°C and 0% rain reported.

You: What's the temperature in Hyderabad?

[TOOL CALL] get_weather({'city': 'Hyderabad'})

Assistant: The current temperature in Hyderabad is
29.9°C (feels like 30.1°C) with a clear sky.

You: exit

Assistant: Goodbye! Have a great day.
```

*Weather values above are illustrative outputs from development testing and will vary with actual weather conditions.*

## Testing

The project includes separate test scripts for validating individual components.

### Test Gemini API connectivity

```bash
python test.py
```

### Test weather API integration

```bash
python test_weather.py
```

### Test Gemini function calling

```bash
python test_llm.py
```

These tests help verify Gemini connectivity, weather retrieval, and the function-calling workflow independently.

## APIs and Documentation

- [Google Gemini API](https://ai.google.dev/gemini-api/docs)
- [Google Gen AI Python SDK](https://github.com/googleapis/python-genai)
- [Open-Meteo Weather API](https://open-meteo.com/en/docs)
- [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api)

## Error Handling

The application includes handling for:

- Empty user input.
- Invalid or unrecognized city names.
- Weather API failures.
- Gemini API request failures.
- Temporary service unavailability.
- Graceful application termination.

Gemini API rate limits depend on the selected model and account tier. Temporary service errors and quota exhaustion may require waiting before making further requests.

## Future Improvements

- Add weather forecasts for upcoming days.
- Support multiple cities in a single request.
- Add automatic retry and exponential backoff for transient API errors.
- Improve structured logging and automated test coverage.
- Develop a web-based user interface.
- Add conversation context for follow-up weather questions.

## Author

**Santhiya Krishnamoorthy**

B.E. Computer Science and Engineering

GitHub: https://github.com/YOUR_USERNAME

---

Developed as part of the AdhokAI technical assignment.
