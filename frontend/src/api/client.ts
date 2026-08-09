import axios from 'axios'
import type { AnalysisResponse } from '../types'
import type { Message } from '../types'

const API_BASE = import.meta.env.VITE_API_BASE || '/api'

const api = axios.create({
  baseURL: API_BASE,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  }
})

// Перехватчик ошибок
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error.response?.data || error.message)
    return Promise.reject(error)
  }
)

// Отправка сообщений на анализ
export const analyzeMessages = async (messages: Message[]): Promise<AnalysisResponse> => {
  const response = await api.post('/analyze', { messages })
  return response.data
}

// Анализ демо-данных
export const analyzeDemo = async (): Promise<AnalysisResponse> => {
  const response = await api.post('/analyze/demo')
  return response.data
}

// Получение статистики для дашборда
export const getDashboardStats = async () => {
  const response = await api.get('/dashboard/stats')
  return response.data
}

// Статус ML
export const getMLStatus = async () => {
  const response = await api.get('/analyze/status')
  return response.data
}

export default api
