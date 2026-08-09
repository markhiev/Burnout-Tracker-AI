"""
Детекция стресса и выгорания на основе маркеров в тексте
"""

from typing import Dict, List
from collections import Counter
from app.utils.text_processor import TextProcessor

class StressDetector:
    def __init__(self, language: str = 'ru'):
        self.language = language
        self.text_processor = TextProcessor(language)
        
        # Словари стресс-маркеров
        self.stress_words = [
            'устал', 'устала', 'устали', 'стресс', 'перегруз', 
            'выгорание', 'не справляюсь', 'не справляется',
            'давление', 'дедлайн', 'нервы', 'нервничаю',
            'бессонница', 'тревога', 'измотан', 'измотана',
            'переработка', 'переутомление'
        ]
        
        self.urgency_words = [
            'срочно', 'сейчас', 'немедленно', 'быстрее',
            'прямо сейчас', 'не могу ждать', 'горящий'
        ]
        
        self.negative_self = [
            'я не', 'я не могу', 'я не справляюсь',
            'моя ошибка', 'я виноват', 'я виновата',
            'я плохой', 'я плохая', 'я не справился'
        ]
    
    def analyze_message(self, text: str) -> Dict:
        """Анализ одного сообщения"""
        if not text:
            return {
                "stress_score": 0,
                "stress_markers": {
                    "stress_words": 0,
                    "urgency_markers": 0,
                    "negative_self_reference": 0
                },
                "key_phrases": []
            }
        
        clean_text = self.text_processor.clean_text(text)
        
        # Подсчет маркеров
        markers = {
            'stress_words': sum(1 for w in self.stress_words if w in clean_text),
            'urgency_markers': sum(1 for w in self.urgency_words if w in clean_text),
            'negative_self_reference': sum(1 for w in self.negative_self if w in clean_text)
        }
        
        # Вычисляем stress_score (0-1)
        stress_score = min(1.0, (
            markers['stress_words'] * 0.3 +
            markers['urgency_markers'] * 0.3 +
            markers['negative_self_reference'] * 0.4
        ))
        
        # Извлекаем ключевые фразы
        key_phrases = self.text_processor.extract_key_phrases(clean_text, top_n=3)
        
        return {
            'stress_score': round(stress_score, 2),
            'stress_markers': markers,
            'key_phrases': key_phrases
        }
    
    def analyze_user(self, messages: List[Dict]) -> Dict:
        """Анализ всех сообщений пользователя"""
        if not messages:
            return {
                'avg_stress_score': 0,
                'total_messages': 0,
                'top_markers': {}
            }
        
        scores = []
        all_markers = Counter()
        
        for msg in messages:
            text = msg.get('text', '')
            if text:
                analysis = self.analyze_message(text)
                scores.append(analysis['stress_score'])
                all_markers.update(analysis['stress_markers'])
        
        avg_score = sum(scores) / len(scores) if scores else 0
        
        return {
            'avg_stress_score': round(avg_score, 2),
            'total_messages': len(scores),
            'top_markers': dict(all_markers.most_common(5))
        }
