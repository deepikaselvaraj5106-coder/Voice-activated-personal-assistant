"""Speech Recognition Module for Voice Assistant"""
import speech_recognition as sr
from config import SPEECH_RECOGNITION_TIMEOUT, SPEECH_RECOGNITION_LANGUAGE


class SpeechRecognizer:
    """Handles speech recognition from microphone input"""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = None
        self.audio_available = False
        
        try:
            # try default microphone
            self.microphone = sr.Microphone()
            self.audio_available = True
            print("Audio input (PyAudio) is available")
        except Exception as e:
            print(f"Warning: PyAudio not available or microphone unreachable ({e})")
            self._list_audio_devices()
            print("You can still use weather, news, and reminder features via voice commands through text input")

    def _list_audio_devices(self):
        """Print available microphone devices for troubleshooting"""
        try:
            names = sr.Microphone.list_microphone_names()
            if not names:
                print("No audio devices detected by PyAudio.")
                return
            print("Detected microphone devices:")
            for idx, name in enumerate(names):
                print(f"  [{idx}] {name}")
            print("If your preferred device appears, you can specify it by index when creating `SpeechRecognizer` (see README).")
        except Exception as e:
            print(f"Error listing microphones: {e}")
        
    def listen(self, timeout=SPEECH_RECOGNITION_TIMEOUT):
        """
        Listen to microphone input and return recognized text
        
        Args:
            timeout: Maximum time to listen in seconds
            
        Returns:
            str: Recognized text or empty string if speech not recognized
        """
        if not self.audio_available:
            print("Audio input not available. Please enter text command instead.")
            user_input = input("Enter command: ").strip()
            return user_input.lower() if user_input else ""
        
        try:
            with self.microphone as source:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                print("Listening...")
                
                # Listen to audio
                audio = self.recognizer.listen(source, timeout=timeout)
                
            # Recognize speech using Google Speech Recognition
            print("Processing audio...")
            text = self.recognizer.recognize_google(
                audio, 
                language=SPEECH_RECOGNITION_LANGUAGE
            )
            print(f"You said: {text}")
            return text.lower()
            
        except sr.UnknownValueError:
            print("Sorry, I couldn't understand that.")
            return ""
        except sr.RequestError as e:
            print(f"Network error: {e}")
            return ""
        except sr.WaitTimeoutError:
            print("No speech detected. Please try again.")
            return ""
        except Exception as e:
            print(f"Error in speech recognition: {e}")
            return ""
    
    def listen_for_command(self):
        """
        Listen for a command and extract the intent and parameters
        
        Returns:
            tuple: (intent, parameters) where intent is the action and parameters are details
        """
        text = self.listen()
        if not text:
            return None, None
        
        # Simple command parsing
        words = text.split()
        if not words:
            return None, None
        
        # Determine intent
        intent = self._extract_intent(text, words)
        parameters = self._extract_parameters(text, intent)
        
        return intent, parameters
    
    def _extract_intent(self, text, words):
        """Extract the main intent from spoken text"""
        reminders_keywords = ['remind', 'set reminder', 'reminder']
        weather_keywords = ['weather', 'temperature', 'forecast']
        news_keywords = ['news', 'headlines', 'read news']
        time_keywords = ['time']
        help_keywords = ['help', 'what can i say', 'show commands', 'commands']
        exit_keywords = ['exit', 'quit', 'bye', 'goodbye']
        
        for keyword in reminders_keywords:
            if keyword in text:
                return 'reminder'
        
        for keyword in weather_keywords:
            if keyword in text:
                return 'weather'
        
        for keyword in news_keywords:
            if keyword in text:
                return 'news'
        
        for keyword in time_keywords:
            if keyword in text:
                return 'time'
        
        for keyword in help_keywords:
            if keyword in text:
                return 'help'
        
        for keyword in exit_keywords:
            if keyword in text:
                return 'exit'
        
        return 'unknown'
    
    def _extract_parameters(self, text, intent):
        """Extract parameters based on intent"""
        if intent == 'reminder':
            # Extract reminder message and time
            return {'message': text, 'time': None}
        elif intent == 'weather':
            # Extract location if mentioned
            return {'location': None}
        elif intent == 'news':
            return {'category': 'general'}
        elif intent == 'help':
            return {}
        
        return {}
