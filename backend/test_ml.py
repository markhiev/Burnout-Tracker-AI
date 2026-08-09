"""
Тестирование ML анализатора
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from app.core.analyzer import BurnoutAnalyzer

def test_analyzer():
    print("=" * 60)
    print("🧪 ТЕСТИРОВАНИЕ ML АНАЛИЗАТОРА")
    print("=" * 60)
    
    # Создаем анализатор
    analyzer = BurnoutAnalyzer()
    
    # Тестовые сообщения (2 пользователя с разным настроением)
    messages = [
        # Пользователь 1: высокий риск
        {
            "user_id": "Анна Петрова",
            "text": "Я очень устала, проект выматывает, не справляюсь с нагрузкой",
            "timestamp": "2026-08-10T10:00:00"
        },
        {
            "user_id": "Анна Петрова",
            "text": "Опять дедлайн, нервничаю, не могу уснуть",
            "timestamp": "2026-08-10T14:00:00"
        },
        {
            "user_id": "Анна Петрова",
            "text": "Еще один баг, я не вывезу",
            "timestamp": "2026-08-10T16:00:00"
        },
        
        # Пользователь 2: низкий риск
        {
            "user_id": "Петр Иванов",
            "text": "Всё хорошо, работаем спокойно",
            "timestamp": "2026-08-10T09:00:00"
        },
        {
            "user_id": "Петр Иванов",
            "text": "Сделал задачу, жду ревью",
            "timestamp": "2026-08-10T12:00:00"
        },
        {
            "user_id": "Петр Иванов",
            "text": "Отличная новость! Всё готово к релизу",
            "timestamp": "2026-08-10T15:00:00"
        }
    ]
    
    print(f"\n📝 Тестовых сообщений: {len(messages)}")
    
    # Анализируем всех пользователей
    results = analyzer.analyze_users(messages)
    
    print("\n" + "=" * 60)
    print("📊 РЕЗУЛЬТАТЫ АНАЛИЗА")
    print("=" * 60)
    
    for result in results:
        print(f"\n👤 Пользователь: {result['user_id']}")
        print(f"   📊 Риск: {result['risk_score'] * 100:.0f}%")
        print(f"   🎯 Уровень: {result['level']}")
        print(f"   📝 Сообщений: {result['total_messages']}")
        print(f"   📈 Тональность: {result['breakdown']['sentiment_risk'] * 100:.0f}%")
        print(f"   🔥 Стресс: {result['breakdown']['stress_score'] * 100:.0f}%")
        print(f"   💡 Рекомендации:")
        for rec in result['recommendations']:
            print(f"      • {rec}")
    
    print("\n" + "=" * 60)
    print("✅ Тест завершен")
    print("=" * 60)

if __name__ == "__main__":
    test_analyzer()
