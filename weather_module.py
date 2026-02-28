"""Weather Module for Voice Assistant"""
import requests
from config import WEATHER_API_KEY, DEFAULT_CITY, DEFAULT_COUNTRY


class WeatherChecker:
    """Handles weather information retrieval"""
    
    def __init__(self):
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
        self.api_key = WEATHER_API_KEY
    
    def get_weather(self, city=None, country=None):
        """
        Get current weather for a specified location
        
        Args:
            city (str): City name
            country (str): Country code
            
        Returns:
            dict: Weather information or error message
        """
        if not city:
            city = DEFAULT_CITY
        if not country:
            country = DEFAULT_COUNTRY
        
        # Handle API key validation
        if self.api_key == 'your_openweathermap_api_key':
            return {
                'success': False,
                'message': 'Weather API key not configured. Please set WEATHER_API_KEY in .env file'
            }
        
        try:
            location = f"{city},{country}"
            params = {
                'q': location,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            response = requests.get(self.base_url, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                return self._parse_weather_data(data)
            elif response.status_code == 404:
                return {
                    'success': False,
                    'message': f'City "{city}" not found'
                }
            else:
                return {
                    'success': False,
                    'message': f'Weather API error: {response.status_code}'
                }
        
        except requests.exceptions.Timeout:
            return {
                'success': False,
                'message': 'Request timeout. Please try again.'
            }
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'message': f'Network error: {str(e)}'
            }
        except Exception as e:
            return {
                'success': False,
                'message': f'Error fetching weather: {str(e)}'
            }
    
    def _parse_weather_data(self, data):
        """Parse weather API response"""
        try:
            weather = {
                'success': True,
                'city': data['name'],
                'country': data['sys']['country'],
                'temperature': round(data['main']['temp']),
                'feels_like': round(data['main']['feels_like']),
                'description': data['weather'][0]['description'],
                'humidity': data['main']['humidity'],
                'wind_speed': data['wind']['speed'],
                'pressure': data['main']['pressure']
            }
            return weather
        except KeyError as e:
            return {
                'success': False,
                'message': f'Error parsing weather data: {str(e)}'
            }
    
    def format_weather_message(self, weather_data):
        """Format weather data into readable message"""
        if not weather_data['success']:
            return weather_data['message']
        
        message = f"In {weather_data['city']}, {weather_data['country']}, "
        message += f"it is currently {weather_data['temperature']} degrees "
        message += f"and {weather_data['description']}. "
        message += f"Humidity is {weather_data['humidity']} percent. "
        message += f"Wind speed is {weather_data['wind_speed']} meters per second."
        
        return message
