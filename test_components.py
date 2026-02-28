"""
Quick Start Guide - Example Usage
Run this to test individual components before running the full assistant
"""
from text_to_speech_module import TextToSpeech
from weather_module import WeatherChecker
from news_module import NewsReader
from reminder_module import ReminderManager
from speech_recognition_module import SpeechRecognizer

def test_tts():
    """Test text-to-speech"""
    print("\n" + "="*60)
    print("Testing Text-to-Speech...")
    print("="*60)
    tts = TextToSpeech()
    tts.speak("Hello! This is a test of the text-to-speech system.")
    print("✓ TTS test complete")

def test_speech_recognition():
    """Test speech recognition"""
    print("\n" + "="*60)
    print("Testing Speech Recognition...")
    print("="*60)
    print("Say something (you have 5 seconds)...")
    recognizer = SpeechRecognizer()
    text = recognizer.listen(timeout=5)
    if text:
        print(f"✓ Recognized: {text}")
    else:
        print("✗ No speech recognized")

def test_weather():
    """Test weather module"""
    print("\n" + "="*60)
    print("Testing Weather Module...")
    print("="*60)
    weather = WeatherChecker()
    result = weather.get_weather("New York")
    
    if result['success']:
        message = weather.format_weather_message(result)
        print(f"✓ {message}")
    else:
        print(f"✗ {result['message']}")

def test_news():
    """Test news module"""
    print("\n" + "="*60)
    print("Testing News Module...")
    print("="*60)
    news = NewsReader()
    result = news.get_top_news('technology')
    
    if result['success']:
        print(f"✓ Got {len(result['articles'])} articles")
        for i, article in enumerate(result['articles'][:3], 1):
            print(f"  {i}. {article['title']}")
    else:
        print(f"✗ {result['message']}")

def test_reminders():
    """Test reminder module"""
    print("\n" + "="*60)
    print("Testing Reminder Module...")
    print("="*60)
    reminders = ReminderManager()
    
    # Add a test reminder
    success, msg = reminders.add_reminder("Test reminder", "in 1 minute")
    print(f"{'✓' if success else '✗'} {msg}")
    
    # List reminders
    pending = reminders.list_reminders()
    print(f"✓ Reminders: {len(pending)} pending")

def main():
    """Run all tests"""
    print("\n╔════════════════════════════════════════════════════════════╗")
    print("║     Voice Assistant - Component Tests                      ║")
    print("╚════════════════════════════════════════════════════════════╝")
    
    tests = [
        ("Text-to-Speech", test_tts),
        ("Weather Module", test_weather),
        ("News Module", test_news),
        ("Reminder Module", test_reminders),
        ("Speech Recognition", test_speech_recognition),
    ]
    
    # Run tests (can skip speech recognition if needed)
    for test_name, test_func in tests[:-1]:  # Skip speech recognition by default
        try:
            test_func()
        except Exception as e:
            print(f"✗ {test_name} failed: {e}")
    
    print("\n" + "="*60)
    print("Component tests complete!")
    print("="*60)
    print("\nTo start the full Voice Assistant, run:")
    print("  python voice_assistant.py")

if __name__ == "__main__":
    main()
