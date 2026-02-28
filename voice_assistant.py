"""
Voice-Activated Personal Assistant
Main application module that orchestrates all features
"""
from speech_recognition_module import SpeechRecognizer
from text_to_speech_module import TextToSpeech
from weather_module import WeatherChecker
from news_module import NewsReader
from reminder_module import ReminderManager
from datetime import datetime
import time


class VoiceAssistant:
    """Main voice assistant class"""
    
    def __init__(self):
        print("Initializing Voice Assistant...")
        self.speech_recognizer = SpeechRecognizer()
        self.tts = TextToSpeech()
        self.weather = WeatherChecker()
        self.news = NewsReader()
        self.reminders = ReminderManager()
        self.running = True
        
        # Announce startup
        self.tts.speak("Voice Assistant started. How can I help you?")
        print("Voice Assistant ready. Say 'help' for available commands.")
    
    def run(self):
        """Main event loop"""
        while self.running:
            try:
                # Check for due reminders
                self._check_due_reminders()
                
                # Listen for commands
                intent, parameters = self.speech_recognizer.listen_for_command()
                
                if not intent:
                    time.sleep(0.5)
                    continue
                
                # Process command
                self._handle_command(intent, parameters)
                
                time.sleep(0.5)
            
            except KeyboardInterrupt:
                self.shutdown()
            except Exception as e:
                print(f"Error in main loop: {e}")
                self.tts.speak("An error occurred. Please try again.")
    
    def _check_due_reminders(self):
        """Check and announce due reminders"""
        due_reminders = self.reminders.check_reminders()
        for reminder in due_reminders:
            message = f"Reminder: {reminder['message']}"
            print(message)
            self.tts.speak(message)
    
    def _handle_command(self, intent, parameters):
        """
        Handle recognized commands
        
        Args:
            intent (str): The recognized intent
            parameters (dict): Command parameters
        """
        if intent == 'weather':
            self._handle_weather(parameters)
        elif intent == 'news':
            self._handle_news(parameters)
        elif intent == 'reminder':
            self._handle_reminder(parameters)
        elif intent == 'time':
            self._handle_time()
        elif intent == 'help':
            self._show_help()
        elif intent == 'exit':
            self.shutdown()
        else:
            message = "Sorry, I didn't recognize that command. Say 'help' for available commands."
            self.tts.speak(message)
    
    def _handle_weather(self, parameters):
        """Handle weather command"""
        city = parameters.get('location') if parameters else None
        
        if not city:
            city = "your current location"
            response = self.weather.get_weather()
        else:
            response = self.weather.get_weather(city=city)
        
        if response['success']:
            message = self.weather.format_weather_message(response)
        else:
            message = response['message']
        
        self.tts.speak(message)
        print(f"\n{message}\n")
    
    def _handle_news(self, parameters):
        """Handle news command"""
        category = parameters.get('category', 'general') if parameters else 'general'
        
        result = self.news.get_top_news(category)
        
        if result['success']:
            # Speak headlines
            message = self.news.format_articles_for_speech(result['articles'], max_articles=3)
            self.tts.speak(message)
            
            # Also print them
            print("\n" + "="*60)
            print(f"Top {category.title()} Headlines:")
            print("="*60)
            for i, article in enumerate(result['articles'][:3], 1):
                print(f"\n{i}. {article['title']}")
                print(f"   Source: {article['source']['name']}")
                print(f"   {article.get('description', 'No description')}")
            print("="*60 + "\n")
        else:
            self.tts.speak(result['message'])
    
    def _handle_reminder(self, parameters):
        """Handle reminder command"""
        message = parameters.get('message', 'Untitled reminder') if parameters else 'Untitled reminder'
        time_str = parameters.get('time') if parameters else None
        
        # Ask for specific time if not provided
        if not time_str or 'remind' in message:
            self.tts.speak("When would you like to be reminded? Say the time.")
            time_str = self.speech_recognizer.listen()
        
        success, response_msg = self.reminders.add_reminder(message, time_str)
        self.tts.speak(response_msg)
        print(response_msg)
    
    def _handle_time(self):
        """Handle time request"""
        current_time = datetime.now().strftime('%I:%M %p')
        message = f"The current time is {current_time}"
        self.tts.speak(message)
        print(f"\n{message}\n")
    
    def _show_help(self):
        """Show help menu"""
        help_text = """
        ============================================
        Voice Assistant Commands:
        ============================================
        - WEATHER: "What's the weather?" or "Check weather"
        - NEWS: "Read the news" or "Show headlines"
        - REMINDER: "Remind me to [task] at [time]"
        - TIME: "What time is it?"
        - LIST REMINDERS: "Show my reminders"
        - HELP: "Show help" or "Help"
        - EXIT: "Exit", "Quit", or "Goodbye"
        
        Example Commands:
        - "Set a reminder to call mom in 30 minutes"
        - "What's the weather in London?"
        - "Read technology news"
        ============================================
        """
        print(help_text)
        self.tts.speak("Available commands: weather, news, reminder, time, and exit.")
    
    def shutdown(self):
        """Shutdown the assistant"""
        self.running = False
        message = "Goodbye!"
        self.tts.speak(message)
        print(f"\n{message}")
        exit(0)


def main():
    """Main entry point"""
    try:
        assistant = VoiceAssistant()
        assistant.run()
    except Exception as e:
        print(f"Fatal error: {e}")
        exit(1)


if __name__ == "__main__":
    main()
