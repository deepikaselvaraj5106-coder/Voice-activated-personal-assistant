# Voice-Activated Personal Assistant

A Python-based voice assistant that performs various tasks including setting reminders, checking weather, and reading news. The assistant features full speech recognition and text-to-speech capabilities for an interactive, hands-free experience.

## Features

### 🎤 Voice Recognition
- Real-time speech recognition using Google's Speech Recognition API
- Support for multiple languages
- Automatic command parsing and intent recognition

### 🔊 Text-to-Speech
- Natural-sounding voice output
- Configurable speech rate and volume
- Support for multiple voices (if available)

### ☀️ Weather Information
- Real-time weather data using OpenWeatherMap API
- Provides temperature, humidity, wind speed, and descriptions
- Location-based queries

### 📰 News Updates
- Top headlines from various categories (business, entertainment, health, science, sports, technology)
- News search functionality
- Multiple article summaries

### ⏰ Reminder Management
- Set reminders with natural language time specifications
- Persistent reminder storage
- Automatic reminder notifications
- Support for various time formats ("in 5 minutes", "at 3 PM", "tomorrow at 9 AM")

### 🕐 Time Query
- Quick time checks in 12-hour format

## Installation

### Prerequisites
- Python 3.7+
- Microphone and speakers
- Internet connection

### Step 1: Clone the repositary
```bash
git clone https://github.com/deepikaselvaraj5106-coder/Voice-activated-personal-assistant
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure API Keys
1. Visit [OpenWeatherMap](https://openweathermap.org/api) and get a free API key
2. Visit [NewsAPI.org](https://newsapi.org/) and get a free API key
3. Copy `.env.example` to `.env`
4. Add your API keys to the `.env` file:
```
WEATHER_API_KEY=your_actual_api_key
NEWS_API_KEY=your_actual_api_key
```

## Usage

### Run the Assistant
```bash
python voice_assistant.py
```

The assistant will:
1. Initialize all modules
2. Announce it's ready with "Voice Assistant started. How can I help you?"
3. Listen for your voice commands
4. Process and respond to commands

### Available Commands

#### Weather
- "What's the weather?"
- "Check weather in London"
- "Temperature in Tokyo"

#### News
- "Read the news"
- "Show headlines"
- "Technology news"
- Categories: business, entertainment, general, health, science, sports, technology

#### Reminders
- "Remind me to call mom in 30 minutes"
- "Set a reminder to take medication at 8 PM"
- "Remind me tomorrow at 9 AM about the meeting"
- "Show my reminders"

#### Other Commands
- "What time is it?"
- "Help"
- "Exit" or "Goodbye"

## Project Structure

```
voiceassistant/
├── voice_assistant.py          # Main application
├── speech_recognition_module.py # Speech recognition handling
├── text_to_speech_module.py    # Text-to-speech synthesis
├── weather_module.py           # Weather information retrieval
├── news_module.py              # News fetching and formatting
├── reminder_module.py          # Reminder management
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
├── .env.example                # API key template
├── reminders.json              # Stored reminders (auto-created)
└── README.md                   # This file
```

## Configuration

### Audio Settings (in `config.py`)
- `TTS_RATE`: Speech rate (default: 150)
- `TTS_VOLUME`: Speech volume 0.0-1.0 (default: 1.0)
- `SPEECH_RECOGNITION_TIMEOUT`: Listening timeout in seconds (default: 10)
- `SPEECH_RECOGNITION_LANGUAGE`: Language code (default: 'en-US')

### Location Settings
- `DEFAULT_CITY`: Default city for weather
- `DEFAULT_COUNTRY`: Default country code

### API Settings
- `MAX_NEWS_ARTICLES`: Maximum news articles to fetch (default: 5)
- `NEWS_LANGUAGE`: News language code (default: 'en')

## API Integration

### OpenWeatherMap API
- Free tier: 1000 calls/day
- Provides real-time weather data
- Sign up: https://openweathermap.org/api

### NewsAPI
- Free tier: 100 requests/day
- Provides top headlines and searchable news
- Sign up: https://newsapi.org/

## Dependencies

- **SpeechRecognition**: Voice input handling
- **pyttsx3**: Text-to-speech synthesis
- **requests**: HTTP requests for APIs
- **APScheduler**: Task scheduling (included for future enhancements)
- **python-dotenv**: Environment variable management

## Troubleshooting

### Microphone Issues
- Ensure microphone is connected and enabled
- Check audio input device in system settings
- Try speaking louder and clearer

### Speech Recognition Errors
- "Could not understand audio": Speak clearly and pronounced
- High background noise affects recognition
- Try adjusting `SPEECH_RECOGNITION_TIMEOUT` in config

### API Errors
- "API key not configured": Copy `.env.example` to `.env` and add your keys
- "Network error": Check internet connection
- "Rate limit exceeded": Add delay between requests

### Text-to-Speech Issues
- No sound output: Check volume settings and speakers
- Try adjusting `TTS_RATE` and `TTS_VOLUME` in config

## Future Enhancements

- Calendar integration
- Email sending capabilities
- Smart home control
- Traffic and public transportation info
- Multiple language support
- Custom command creation
- Voice command learning
- Smart reminders with context

## License

This project is provided as-is for personal use.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify API keys are correctly configured
3. Ensure all dependencies are installed

## Contributing

Feel free to extend this project with additional features or improvements!

---

**Enjoy your personal voice assistant!** 🎉

