"""
Простой обработчик текста без spaCy
"""

import re
from typing import List, Dict
from collections import Counter

class TextProcessor:
    def __init__(self, language: str = 'ru'):
        self.language = language
        
        # Стоп-слова для русского языка (упрощенный список)
        self.stopwords = {
            'ru': ['и', 'в', 'на', 'с', 'по', 'к', 'у', 'из', 'от', 'за', 
                   'для', 'о', 'об', 'при', 'через', 'между', 'без', 'до', 
                   'после', 'во', 'со', 'это', 'этот', 'эта', 'это', 'эти',
                   'тот', 'та', 'те', 'так', 'был', 'была', 'было', 'были',
                   'есть', 'нет', 'да', 'не', 'ни', 'или', 'и', 'что', 'как']
        }
    
    def clean_text(self, text: str) -> str:
        """Очистка текста"""
        if not text:
            return ""
        
        # Удаляем URL
        text = re.sub(r'http\S+|www\S+', '', text)
        
        # Удаляем упоминания и хэштеги
        text = re.sub(r'@\S+|#\S+', '', text)
        
        # Удаляем эмодзи
        emoji_pattern = re.compile("["
                                   u"\U0001F600-\U0001F64F"
                                   u"\U0001F300-\U0001F5FF"
                                   u"\U0001F680-\U0001F6FF"
                                   u"\U0001F1E0-\U0001F1FF"
                                   "]+", flags=re.UNICODE)
        text = emoji_pattern.sub(r'', text)
        
        # Приводим к нижнему регистру
        text = text.lower()
        
        # Удаляем лишние пробелы
        text = re.sub(r'\s+', ' ', text).strip()
        
        return text
    
    def tokenize(self, text: str) -> List[str]:
        """Токенизация"""
        return text.split()
    
    def extract_key_phrases(self, text: str, top_n: int = 5) -> List[str]:
        """Извлечение ключевых фраз"""
        words = self.tokenize(text)
        stopwords = self.stopwords.get(self.language, [])
        
        # Фильтруем стоп-слова
        filtered = [w for w in words if w not in stopwords and len(w) > 2]
        
        counter = Counter(filtered)
        return [word for word, _ in counter.most_common(top_n)]
