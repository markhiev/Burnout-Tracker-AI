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

export interface RealStats {
  total_analyses: number
  total_messages: number
  avg_risk: number
  high_risk_count: number
  medium_risk_count: number
  low_risk_count: number
  last_analysis_date: string | null
  last_analysis_id: number | null
}

export interface TrendPoint {
  date: string
  avg_risk: number
  total_users: number
  high_risk_count: number
  total_messages: number
}

export interface TopRiskyUser {
  user_id: string
  risk_score: number
  level: string
  total_messages: number
}

export interface HistoryItem {
  id: number
  date: string
  avg_risk: number
  total_users: number
  total_messages: number
  high_risk_count: number
}

export interface AnalysisResponse {
  success: boolean
  results: UserRiskAnalysis[]
  stats: DashboardStats
  error?: string
}
