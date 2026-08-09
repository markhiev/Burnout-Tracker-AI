// Модели данных для фронтенда

export interface Message {
  user_id: string
  text: string
  timestamp: string
}

export interface RiskBreakdown {
  sentiment_risk: number
  stress_score: number
  activity_risk?: number
}

export interface UserRiskAnalysis {
  user_id: string
  risk_score: number
  level: 'low' | 'medium' | 'high'
  color: string
  breakdown: RiskBreakdown
  total_messages: number
  timestamp: string
  recommendations: string[]
}

export interface DashboardStats {
  total_users: number
  avg_risk: number
  high_risk_count: number
  medium_risk_count: number
  low_risk_count: number
  total_messages: number
  risk_trend: 'increasing' | 'decreasing' | 'stable'
}

export interface AnalysisResponse {
  success: boolean
  results: UserRiskAnalysis[]
  stats: DashboardStats
  error?: string
}
