"""News Module for Voice Assistant"""
import requests
from config import NEWS_API_KEY, NEWS_LANGUAGE, MAX_NEWS_ARTICLES
from datetime import datetime, timedelta


class NewsReader:
    """Handles news retrieval and reading"""
    
    def __init__(self):
        self.base_url = "https://newsapi.org/v2/top-headlines"
        self.api_key = NEWS_API_KEY
    
    def get_top_news(self, category='general'):
        """
        Get top news headlines
        
        Args:
            category (str): News category (business, entertainment, health, science, sports, technology)
            
        Returns:
            dict: News articles or error message
        """
        # Handle API key validation
        if self.api_key == 'your_newsapi_api_key':
            return {
                'success': False,
                'message': 'News API key not configured. Please set NEWS_API_KEY in .env file'
            }
        
        valid_categories = ['business', 'entertainment', 'general', 'health', 'science', 'sports', 'technology']
        if category not in valid_categories:
            category = 'general'
        
        try:
            params = {
                'category': category,
                'language': NEWS_LANGUAGE,
                'apiKey': self.api_key,
                'pageSize': MAX_NEWS_ARTICLES
            }
            
            response = requests.get(self.base_url, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                if data['status'] == 'ok':
                    return {
                        'success': True,
                        'articles': data['articles'],
                        'total_results': data['totalResults']
                    }
                else:
                    return {
                        'success': False,
                        'message': f"API error: {data.get('message', 'Unknown error')}"
                    }
            else:
                return {
                    'success': False,
                    'message': f'News API error: {response.status_code}'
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
                'message': f'Error fetching news: {str(e)}'
            }
    
    def format_articles_for_speech(self, articles, max_articles=3):
        """Format articles into readable speech format"""
        if not articles or len(articles) == 0:
            return "No articles found."
        
        message = "Here are the top headlines. "
        for i, article in enumerate(articles[:max_articles], 1):
            title = article.get('title', 'No title')
            source = article.get('source', {}).get('name', 'Unknown source')
            message += f"Number {i}: {title} from {source}. "
        
        return message
    
    def format_full_article(self, article):
        """Format a single article with description"""
        title = article.get('title', 'No title')
        source = article.get('source', {}).get('name', 'Unknown source')
        description = article.get('description', 'No description available')
        
        message = f"{title} from {source}. {description}"
        return message
    
    def search_news(self, query):
        """
        Search for specific news topics
        
        Args:
            query (str): Search query
            
        Returns:
            dict: News articles or error message
        """
        search_url = "https://newsapi.org/v2/everything"
        
        if self.api_key == 'your_newsapi_api_key':
            return {
                'success': False,
                'message': 'News API key not configured.'
            }
        
        try:
            # Get news from past 7 days
            one_week_ago = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
            
            params = {
                'q': query,
                'language': NEWS_LANGUAGE,
                'from': one_week_ago,
                'sortBy': 'popularity',
                'apiKey': self.api_key,
                'pageSize': MAX_NEWS_ARTICLES
            }
            
            response = requests.get(search_url, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                if data['status'] == 'ok':
                    return {
                        'success': True,
                        'articles': data['articles'],
                        'total_results': data['totalResults']
                    }
                else:
                    return {
                        'success': False,
                        'message': f"API error: {data.get('message', 'Unknown error')}"
                    }
            else:
                return {
                    'success': False,
                    'message': f'Search API error: {response.status_code}'
                }
        
        except Exception as e:
            return {
                'success': False,
                'message': f'Error searching news: {str(e)}'
            }
