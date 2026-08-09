"""
Анализ тональности текста с использованием BERT
"""

import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from typing import List, Dict
import numpy as np

class SentimentAnalyzer:
    def __init__(self):
        self.model_name = "cointegrated/rubert-tiny-toxicity"
        
        # Определяем устройство для вычислений
        if torch.cuda.is_available():
            self.device = torch.device('cuda')
        elif torch.backends.mps.is_available():
            self.device = torch.device('mps')
        else:
            self.device = torch.device('cpu')
        
        print(f"🔵 Используем устройство: {self.device}")
        
        # Загружаем модель
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForSequenceClassification.from_pretrained(self.model_name)
            self.model.to(self.device)
            self.model.eval()
            self.loaded = True
            print(f"✅ Модель тональности загружена: {self.model_name}")
        except Exception as e:
            print(f"❌ Ошибка загрузки модели: {e}")
            self.loaded = False
    
    def predict(self, text: str) -> Dict:
        """
        Предсказание тональности текста
        
        Returns:
            Dict: {
                'risk_score': float (0-1),
                'sentiment': {'toxic': float, 'non_toxic': float}
            }
        """
        if not self.loaded or not text or not text.strip():
            return {
                "risk_score": 0.5,
                "sentiment": {
                    "toxic": 0.5,
                    "non_toxic": 0.5
                }
            }
        
        try:
            # Токенизация
            inputs = self.tokenizer(
                text,
                truncation=True,
                padding=True,
                max_length=512,
                return_tensors='pt'
            )
            inputs = {k: v.to(self.device) for k, v in inputs.items()}
            
            # Инференс
            with torch.no_grad():
                outputs = self.model(**inputs)
                probabilities = torch.softmax(outputs.logits, dim=-1)
                probs = probabilities.cpu().numpy()[0]
            
            return {
                "risk_score": float(probs[0]),
                "sentiment": {
                    "toxic": float(probs[0]),
                    "non_toxic": float(probs[1])
                }
            }
        except Exception as e:
            print(f"⚠️ Ошибка при предсказании: {e}")
            return {
                "risk_score": 0.5,
                "sentiment": {
                    "toxic": 0.5,
                    "non_toxic": 0.5
                }
            }
    
    def predict_batch(self, texts: List[str]) -> List[Dict]:
        """Предсказание для списка текстов"""
        results = []
        for text in texts:
            if text and text.strip():
                results.append(self.predict(text))
        return results
