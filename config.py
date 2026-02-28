# Configuration file for Voice Assistant
import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
WEATHER_API_KEY = os.getenv('WEATHER_API_KEY', 'your_openweathermap_api_key')
NEWS_API_KEY = os.getenv('NEWS_API_KEY', 'your_newsapi_api_key')

# Locations
DEFAULT_CITY = os.getenv('DEFAULT_CITY', 'New York')
DEFAULT_COUNTRY = os.getenv('DEFAULT_COUNTRY', 'US')

# Voice Settings
SPEECH_RECOGNITION_TIMEOUT = 10  # seconds
SPEECH_RECOGNITION_LANGUAGE = 'en-US'

# TTS Settings
TTS_RATE = 150
TTS_VOLUME = 1.0

# Reminders
REMINDERS_FILE = 'reminders.json'

# News Settings
NEWS_LANGUAGE = 'en'
MAX_NEWS_ARTICLES = 5
