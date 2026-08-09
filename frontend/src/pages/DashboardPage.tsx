import React, { useState, useEffect } from 'react'
import { Row, Col, Card, Statistic, Spin, Alert, Button, Tag, Space } from 'antd'
import {
  UserOutlined,
  WarningOutlined,
  CheckCircleOutlined,
  MessageOutlined,
  ReloadOutlined,
  ArrowUpOutlined,
  ArrowDownOutlined,
} from '@ant-design/icons'
import { analyzeDemo } from '../api/client'
import { DashboardStats, UserRiskAnalysis } from '../types'

const DashboardPage: React.FC = () => {
  const [loading, setLoading] = useState(true)
  const [stats, setStats] = useState<DashboardStats | null>(null)
  const [users, setUsers] = useState<UserRiskAnalysis[]>([])
  const [error, setError] = useState<string | null>(null)

  const loadData = async () => {
    setLoading(true)
    setError(null)
    
    try {
      const response = await analyzeDemo()
      if (response.success) {
        setStats(response.stats)
        setUsers(response.results)
      } else {
        setError(response.error || 'Ошибка загрузки данных')
      }
    } catch (err) {
      setError('Не удалось загрузить данные')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadData()
  }, [])

  if (loading) {
    return (
      <div style={{ display: 'flex', justifyContent: 'center', padding: '50px 0' }}>
        <Spin size="large" tip="Загрузка данных..." />
      </div>
    )
  }

  if (error) {
    return (
      <Alert
        message="Ошибка"
        description={error}
        type="error"
        showIcon
        action={
          <Button size="small" type="primary" onClick={loadData}>
            Повторить
          </Button>
        }
      />
    )
  }

  if (!stats) {
    return (
      <Alert
        message="Нет данных"
        description="Загрузите данные для анализа"
        type="info"
        showIcon
      />
    )
  }

  // Карточки статистики
  const statsCards = [
    {
      title: 'Всего сотрудников',
      value: stats.total_users,
      icon: <UserOutlined />,
      color: '#1890ff',
    },
    {
      title: 'Средний риск',
      value: `${(stats.avg_risk * 100).toFixed(0)}%`,
      icon: <WarningOutlined />,
      color: stats.avg_risk > 0.6 ? '#ff4d4f' : '#52c41a',
    },
    {
      title: 'Высокий риск',
      value: stats.high_risk_count,
      icon: <WarningOutlined />,
      color: '#ff4d4f',
    },
    {
      title: 'Всего сообщений',
      value: stats.total_messages,
      icon: <MessageOutlined />,
      color: '#1890ff',
    },
  ]

  // Цвета для уровня риска
  const getLevelColor = (level: string) => {
    const colors = {
      low: 'success',
      medium: 'warning',
      high: 'error',
    }
    return colors[level as keyof typeof colors] || 'default'
  }

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
        <h2>📊 Общая статистика</h2>
        <Button icon={<ReloadOutlined />} onClick={loadData}>
          Обновить
        </Button>
      </div>

      {/* Карточки статистики */}
      <Row gutter={[16, 16]}>
        {statsCards.map((card, index) => (
          <Col xs={24} sm={12} lg={6} key={index}>
            <Card>
              <Statistic
                title={card.title}
                value={card.value}
                prefix={card.icon}
                valueStyle={{ color: card.color }}
              />
            </Card>
          </Col>
        ))}
      </Row>

      {/* Тренд риска */}
      <Row gutter={[16, 16]} style={{ marginTop: 16 }}>
        <Col span={24}>
          <Card title="📈 Тренд риска">
            <div>
              {stats.risk_trend === 'increasing' && (
                <div style={{ color: '#ff4d4f' }}>
                  <ArrowUpOutlined /> Риск увеличивается
                </div>
              )}
              {stats.risk_trend === 'decreasing' && (
                <div style={{ color: '#52c41a' }}>
                  <ArrowDownOutlined /> Риск снижается
                </div>
              )}
              {stats.risk_trend === 'stable' && (
                <div style={{ color: '#faad14' }}>
                  ↔ Риск стабилен
                </div>
              )}
            </div>
          </Card>
        </Col>
      </Row>

      {/* Детальный анализ по пользователям */}
      <div style={{ marginTop: 24 }}>
        <h3>👥 Детальный анализ по сотрудникам</h3>
        <Row gutter={[16, 16]}>
          {users.map((user) => (
            <Col xs={24} sm={12} lg={8} key={user.user_id}>
              <Card
                style={{ borderRadius: 12 }}
                bodyStyle={{ padding: 16 }}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                  <div>
                    <div style={{ fontWeight: 500, fontSize: 16 }}>
                      {user.user_id}
                    </div>
                    <div style={{ fontSize: 12, color: '#666' }}>
                      {user.total_messages} сообщений
                    </div>
                  </div>
                  <div
                    style={{
                      padding: '4px 12px',
                      borderRadius: 20,
                      background: user.color,
                      color: 'white',
                      fontSize: 14,
                      fontWeight: 500,
                    }}
                  >
                    {(user.risk_score * 100).toFixed(0)}%
                  </div>
                </div>
                
                <div style={{ marginTop: 12 }}>
                  <Space size={4}>
                    <Tag color={getLevelColor(user.level)}>
                      {user.level === 'low' ? 'Низкий' : 
                       user.level === 'medium' ? 'Средний' : 'Высокий'}
                    </Tag>
                    <Tag>Тональность: {(user.breakdown.sentiment_risk * 100).toFixed(0)}%</Tag>
                    <Tag color="orange">Стресс: {(user.breakdown.stress_score * 100).toFixed(0)}%</Tag>
                  </Space>
                </div>

                {user.recommendations.length > 0 && (
                  <div style={{ marginTop: 8 }}>
                    <div style={{ fontSize: 12, color: '#666' }}>💡 Рекомендации:</div>
                    {user.recommendations.slice(0, 2).map((rec, idx) => (
                      <div key={idx} style={{ fontSize: 12, color: '#1890ff', marginTop: 2 }}>
                        • {rec}
                      </div>
                    ))}
                  </div>
                )}
              </Card>
            </Col>
          ))}
        </Row>
      </div>
    </div>
  )
}

export default DashboardPage
