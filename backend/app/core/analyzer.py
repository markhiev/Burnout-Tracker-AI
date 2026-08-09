"""
Основной анализатор выгорания.
Объединяет анализ тональности и детекцию стресса.
"""

from typing import List, Dict
from datetime import datetime
import numpy as np

from app.core.sentiment import SentimentAnalyzer
from app.core.stress_detector import StressDetector

class BurnoutAnalyzer:
    def __init__(self):
        print("🚀 Инициализация анализатора Burnout Analyzer...")
        self.sentiment = SentimentAnalyzer()
        self.stress = StressDetector('ru')
        print("✅ Анализатор готов к работе")
    
    def analyze_user(self, messages: List[Dict]) -> Dict:
        """Анализ одного пользователя"""
        if not messages:
            return None
        
        # === 1. Анализ стресса ===
        stress_analysis = self.stress.analyze_user(messages)
        stress_score = stress_analysis.get('avg_stress_score', 0)
        
        # === 2. Анализ тональности ===
        texts = [m.get('text', '') for m in messages if m.get('text')]
        sentiment_results = [self.sentiment.predict(text) for text in texts if text]
        
        if sentiment_results:
            avg_sentiment_risk = np.mean([r['risk_score'] for r in sentiment_results])
        else:
            avg_sentiment_risk = 0.5
        
        # === 3. Комбинированный риск ===
        risk_score = (avg_sentiment_risk * 0.4 + stress_score * 0.6)
        risk_score = round(min(1.0, risk_score), 2)
        
        # === 4. Уровень риска ===
        if risk_score < 0.3:
            level = 'low'
            color = '#52c41a'
        elif risk_score < 0.6:
            level = 'medium'
            color = '#faad14'
        else:
            level = 'high'
            color = '#ff4d4f'
        
        # === 5. Рекомендации ===
        recommendations = self._get_recommendations(risk_score, level)
        
        return {
            'user_id': messages[0].get('user_id', 'unknown'),
            'risk_score': risk_score,
            'level': level,
            'color': color,
            'breakdown': {
                'sentiment_risk': round(avg_sentiment_risk, 2),
                'stress_score': stress_score,
                'activity_risk': 0.0  # будет добавлено в этапе 4
            },
            'total_messages': len(messages),
            'timestamp': datetime.now().isoformat(),
            'recommendations': recommendations
        }
    
    def analyze_users(self, messages: List[Dict]) -> List[Dict]:
        """Анализ всех пользователей"""
        from collections import defaultdict
        
        # Группируем сообщения по пользователям
        users_messages = defaultdict(list)
        for msg in messages:
            user_id = msg.get('user_id', 'unknown')
            users_messages[user_id].append(msg)
        
        # Анализируем каждого пользователя
        results = []
        for user_id, user_messages in users_messages.items():
            result = self.analyze_user(user_messages)
            if result:
                results.append(result)
        
        return results
    
    def _get_recommendations(self, risk_score: float, level: str) -> List[str]:
        """Генерация персонализированных рекомендаций"""
        recommendations = []
        
        if level == 'high':
            recommendations = [
                "🚨 Критический риск выгорания",
                "📞 Рекомендуется консультация с HR-специалистом",
                "🔄 Пересмотрите текущую нагрузку и дедлайны",
                "✈️ Рассмотрите возможность взять отпуск",
                "💆 Практикуйте техники релаксации"
            ]
        elif level == 'medium':
            recommendations = [
                "⚠️ Повышенный уровень стресса",
                "📊 Отслеживайте свое состояние ближайшую неделю",
                "🧘 Практикуйте техники релаксации",
                "📅 Попробуйте сократить рабочий день на 1 час",
                "🗣️ Обсудите нагрузку с руководителем"
            ]
        else:
            recommendations = [
                "✅ Уровень стресса в норме",
                "🌟 Продолжайте поддерживать здоровый баланс",
                "📈 Выявление потенциальных триггеров стресса",
                "💪 Сохраняйте режим работы и отдыха"
            ]
        
        return recommendations
