# SETUP GUIDE - Voice-Activated Personal Assistant

Follow these steps to set up and run the Voice Assistant on your system.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Installation Steps](#installation-steps)
3. [API Key Configuration](#api-key-configuration)
4. [Testing the Installation](#testing-the-installation)
5. [Running the Assistant](#running-the-assistant)

## Prerequisites

Before starting, ensure you have:
- **Python 3.7 or higher** installed
- **pip** (Python package manager)
- A working **microphone** and **speakers**
- **Internet connection** (for API calls)
- Administrator access for audio device configuration

### Check Python Installation
```bash
python --version
pip --version
```

## Installation Steps

### Step 1: Navigate to Project Directory
```bash
cd c:\Users\Deeipka\Desktop\voiceassistant
```

### Step 2: Create Virtual Environment (Optional but Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate
```

On Linux/Mac:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- SpeechRecognition: Speech-to-text functionality
- pyttsx3: Text-to-speech synthesis
- requests: API communication
- python-dotenv: Environment variable management

### Step 4: Verify Installation
```bash
python -c "import speech_recognition; import pyttsx3; import requests; print('All dependencies installed successfully!')"
```

## API Key Configuration

> ⚠️ **Keep these keys private.** Do not commit the `.env` file to version control.

The assistant uses two external services; you must provide free API keys for both.

### 1. Obtain Your API Keys

#### OpenWeatherMap
1. Visit https://openweathermap.org/api and sign up for a free account.
2. After logging in, go to the **API keys** section of your profile.
3. Copy the default key (it will look like a long alphanumeric string).

#### NewsAPI
1. Go to https://newsapi.org/ and click **Get API Key**.
2. Register with your email (no credit card required) and verify your account.
3. Your key will appear on the dashboard; copy it.

### 2. Store Keys in Environment File
1. From the project root, duplicate the template:
    ```powershell
    copy .env.example .env
    ```
   On Linux/macOS:
    ```bash
    cp .env.example .env
    ```
2. Open the new `.env` file in a text editor and replace the placeholder values with the keys you copied:
    ```text
    WEATHER_API_KEY=your_openweathermap_key_here
    NEWS_API_KEY=your_newsapi_key_here
    DEFAULT_CITY=New York         # optional, change as desired
    DEFAULT_COUNTRY=US            # optional, change as desired
    ```
3. Save and close the file.

### 3. Verify the Keys Are Loaded

Before running the assistant, you can quickly check that the environment variables are available:
```powershell
python -c "from config import WEATHER_API_KEY, NEWS_API_KEY; print('Weather key:', WEATHER_API_KEY); print('News key:', NEWS_API_KEY)"
```
Both values should print the strings you entered. If either one still shows the placeholder text (`your_openweathermap_api_key` or `your_newsapi_api_key`), re-open `.env` and correct it.

### Example .env File
```text
WEATHER_API_KEY=a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6
NEWS_API_KEY=abcdef1234567890abcdef1234567890ab
DEFAULT_CITY=New York
DEFAULT_COUNTRY=US
```

## Testing the Installation

### Test 1: Check Python Dependencies
```bash
python test_components.py
```

This tests:
- Text-to-speech synthesis
- Weather API integration
- News API integration
- Reminder system
- (Optional) Speech recognition

### Test 2: Test Microphone
```bash
python -c "import speech_recognition; print('Microphone access OK')"
```

### Test 3: Test Text-to-Speech
```bash
python -c "import pyttsx3; engine = pyttsx3.init(); engine.say('Hello'); engine.runAndWait()"
```

If you hear "Hello", audio output is working!

## Running the Assistant

### Basic Start
```bash
python voice_assistant.py
```

### What to Expect
1. "Voice Assistant started. How can I help you?"
2. System enters listening mode
3. Speak a command clearly
4. Assistant processes and responds

### Example Commands to Try
- "What's the weather?"
- "Read the news"
- "Remind me to drink water in 5 minutes"
- "What time is it?"
- "Help"

## Troubleshooting

### Issue: "No module named 'speech_recognition'"
**Solution:** Install requirements again
```bash
pip install -r requirements.txt
```

### Issue: "Could not connect to microphone" or "Audio input not available"
**Solution:**
- Confirm your microphone is connected and selected in Windows Sound settings:
  - Open Settings → System → Sound → Input
  - Choose the correct device and click "Test your microphone".
  - Make sure the app has permission to use the microphone (Settings → Privacy & security → Microphone).
- The assistant uses **PyAudio** for audio capture. On Windows you may need to install a prebuilt wheel:
  ```powershell
  pip install pipwin
  pipwin install pyaudio
  ```
  or try:
  ```powershell
  pip install pyaudio
  ```
  If installation fails, download the matching wheel from https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio and install with
  ```powershell
  pip install C:\path\to\PyAudio‑<version>‑cp<XY>‑win_amd64.whl
  ```
- After installing PyAudio restart the assistant. You should see `Audio input (PyAudio) is available` printed at startup.

If the microphone still isn't detected, fall back to typing commands at the prompt; the assistant will continue to work except for vocal recognition.

### Issue: "API key not configured"
**Solution:** Verify .env file
- Check that `.env` file exists in project directory (not `.env.example`)
- Verify API keys are correctly pasted (no extra spaces)
- Restart the application

### Issue: "Network error" when fetching weather/news
**Solution:** Check internet connection and API limits
- Verify you have active internet connection
- Check if API rate limit is exceeded (free tier: 1000 calls/day for weather, 100/day for news)
- Wait a few minutes and try again

### Issue: No sound output from TTS
**Solution:** Check audio configuration
- Verify speakers are connected and enabled
- Check volume settings
- Test with: `python -c "import pyttsx3; pyttsx3.init().say('test'); pyttsx3.init().runAndWait()"`

### Issue: Speech recognition not working
**Solution:** Microphone and internet verification
- Test microphone with system recording
- Ensure internet connection is stable
- Speak clearly and avoid background noise
- Increase `SPEECH_RECOGNITION_TIMEOUT` in config.py (default: 10 seconds)

## Advanced Configuration

### Modify Audio Settings
Edit `config.py`:
```python
TTS_RATE = 150        # Higher = faster (100-400)
TTS_VOLUME = 1.0      # 0.0-1.0
SPEECH_RECOGNITION_TIMEOUT = 10  # Seconds to listen
```

### Change Default Location
Edit `.env`:
```
DEFAULT_CITY=London
DEFAULT_COUNTRY=UK
```

### Modify News Categories
The assistant supports: business, entertainment, general, health, science, sports, technology

## Keeping the Assistant Running

### Option 1: Keep Terminal Open
Just run and keep the command window open (press Ctrl+C to exit)

### Option 2: Run in Background (Windows)
Keep the window open or use task scheduler for automated starts

### Option 3: Create Batch File
Create a file named `start_assistant.bat`:
```batch
@echo off
cd c:\Users\Deeipka\Desktop\voiceassistant
python voice_assistant.py
pause
```

Then double-click to run.

## Next Steps

1. Start using the assistant with voice commands
2. Explore different features (weather, news, reminders)
3. Customize settings in `config.py` and `.env`
4. Check `README.md` for full feature documentation
5. Explore code to understand implementation

## Additional Resources

- OpenWeatherMap Docs: https://openweathermap.org/weather-conditions
- NewsAPI Docs: https://newsapi.org/docs
- SpeechRecognition Docs: https://github.com/Uberi/speech_recognition/blob/master/README.rst
- pyttsx3 Docs: https://pyttsx3.readthedocs.io/

---

**Setup Complete!** You're ready to use your voice assistant. 🎉

If you encounter any issues, refer to the Troubleshooting section above.
