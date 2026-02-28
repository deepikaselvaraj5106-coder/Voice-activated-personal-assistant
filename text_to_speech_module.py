"""Text-to-Speech Module for Voice Assistant"""
import pyttsx3
from config import TTS_RATE, TTS_VOLUME


class TextToSpeech:
    """Handles text-to-speech synthesis"""
    
    def __init__(self):
        self.engine = pyttsx3.init()
        self.set_properties()
    
    def set_properties(self):
        """Configure TTS engine properties"""
        self.engine.setProperty('rate', TTS_RATE)
        self.engine.setProperty('volume', TTS_VOLUME)
        
        # Set voice (optional - can cycle through available voices)
        voices = self.engine.getProperty('voices')
        if voices:
            self.engine.setProperty('voice', voices[0].id)
    
    def speak(self, text):
        """
        Convert text to speech and play it
        
        Args:
            text (str): The text to speak
        """
        try:
            print(f"Speaking: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"Error in text-to-speech: {e}")
    
    def speak_async(self, text):
        """
        Convert text to speech asynchronously (doesn't block)
        
        Args:
            text (str): The text to speak
        """
        try:
            self.engine.say(text)
            self.engine.startLoop(False)
            while self.engine._inLoop:
                self.engine.iterate()
            self.engine.endLoop()
        except Exception as e:
            print(f"Error in async text-to-speech: {e}")
    
    def set_rate(self, rate):
        """Change speech rate"""
        self.engine.setProperty('rate', rate)
    
    def set_volume(self, volume):
        """Change speech volume (0.0 to 1.0)"""
        self.engine.setProperty('volume', min(1.0, max(0.0, volume)))
    
    def get_available_voices(self):
        """Get list of available voices"""
        voices = self.engine.getProperty('voices')
        return [voice.name for voice in voices]
