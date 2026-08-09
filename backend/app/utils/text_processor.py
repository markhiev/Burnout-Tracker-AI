"""
Обработка текста: очистка, токенизация, извлечение ключевых фраз
"""

import re
import spacy
from typing import List, Dict
from collections import Counter

class TextProcessor:
    def __init__(self, language: str = 'ru'):
        self.language = language
        
        # Загружаем модель spaCy
        try:
            if language == 'ru':
                self.nlp = spacy.load("ru_core_news_sm")
            else:
                self.nlp = spacy.load("en_core_web_sm")
            print(f"✅ spaCy модель загружена для языка: {language}")
        except Exception as e:
            self.nlp = None
            print(f"⚠️ Не удалось загрузить spaCy модель: {e}")
    
    def clean_text(self, text: str) -> str:
        """Очистка текста от мусора"""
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
        """Разбиваем текст на слова"""
        if not text:
            return []
        
        if self.nlp:
            doc = self.nlp(text)
            return [token.text for token in doc if not token.is_punct and not token.is_space]
        
        # Fallback: просто разбиваем по пробелам
        return text.split()
    
    def extract_key_phrases(self, text: str, top_n: int = 5) -> List[str]:
        """Извлекаем ключевые фразы из текста"""
        if not text:
            return []
        
        words = self.tokenize(text)
        
        if self.nlp:
            # Фильтруем стоп-слова
            doc = self.nlp(text)
            words = [token.text for token in doc 
                    if token.is_alpha and not token.is_stop]
        
        counter = Counter(words)
        return [word for word, _ in counter.most_common(top_n)]
