import axios from 'axios'
import type { AnalysisResponse } from '../types'

const API_BASE = import.meta.env.VITE_API_BASE || '/api'

const api = axios.create({
  baseURL: API_BASE,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  }
})

// Добавляем токен в каждый запрос
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

// Перехватчик ошибок
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      window.location.href = '/login'
    }
    console.error('API Error:', error.response?.data || error.message)
    return Promise.reject(error)
  }
)

// === Анализ ===

export const analyzeMessages = async (messages: any[]): Promise<AnalysisResponse> => {
  const response = await api.post('/analyze', { messages })
  return response.data
}

export const analyzeDemo = async (): Promise<AnalysisResponse> => {
  const response = await api.post('/analyze/demo')
  return response.data
}

// === Дашборд ===

export const getRealStats = async () => {
  const response = await api.get('/dashboard/real-stats')
  return response.data
}

export const getTrend = async (days: number = 7) => {
  const response = await api.get(`/dashboard/trend?days=${days}`)
  return response.data
}

export const getTopRisky = async (limit: number = 5) => {
  const response = await api.get(`/dashboard/top-risky?limit=${limit}`)
  return response.data
}

export const getHistorySummary = async (limit: number = 10) => {
  const response = await api.get(`/dashboard/history-summary?limit=${limit}`)
  return response.data
}

// === Авторизация ===

export const login = async (username: string, password: string) => {
  const formData = new URLSearchParams()
  formData.append('username', username)
  formData.append('password', password)
  
  const response = await axios.post(`${API_BASE}/auth/login`, formData, {
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
    }
  })
  
  if (response.data.access_token) {
    localStorage.setItem('token', response.data.access_token)
    
    const userResponse = await api.get('/auth/me', {
      headers: {
        Authorization: `Bearer ${response.data.access_token}`
      }
    })
    
    localStorage.setItem('user', JSON.stringify(userResponse.data))
  }
  
  return response.data
}

export const register = async (username: string, email: string, password: string) => {
  const response = await axios.post(`${API_BASE}/auth/register`, {
    username,
    email,
    password
  })
  return response.data
}

export const logout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('user')
  window.location.href = '/login'
}

// === Управление пользователями (только admin) ===

export const getUsers = async () => {
  const response = await api.get('/dashboard/users')
  return response.data
}

export const updateUserRole = async (userId: number, role: string) => {
  const response = await api.post(`/dashboard/users/${userId}/role`, { role })
  return response.data
}

// === AI-Чат ===

export const sendChatMessage = async (message: string) => {
  const response = await api.post('/chat', { message })
  return response.data
}

export const getChatHistory = async (limit: number = 20) => {
  const response = await api.get(`/chat/history?limit=${limit}`)
  return response.data
}

export default api
