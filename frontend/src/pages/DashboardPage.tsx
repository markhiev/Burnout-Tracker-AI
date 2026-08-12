import { useState, useEffect } from 'react'
import { Row, Col, Card, Statistic, Spin, Alert, Button, Space, Tag, Divider } from 'antd'
import {
  UserOutlined,
  WarningOutlined,
  CheckCircleOutlined,
  MessageOutlined,
  ReloadOutlined,
  ArrowUpOutlined,
  ArrowDownOutlined,
  ClockCircleOutlined,
} from '@ant-design/icons'
import { getRealStats, getTrend, getTopRisky, getHistorySummary } from '../api/client'
import TrendChart from '../components/Dashboard/TrendChart'
import RiskDistribution from '../components/Dashboard/RiskDistribution'
import type { RealStats, TrendPoint, TopRiskyUser, HistoryItem } from '../types'
import { getUserRole } from '../utils/roles'

const DashboardPage: React.FC = () => {
  const [loading, setLoading] = useState(true)
  const [stats, setStats] = useState<RealStats | null>(null)
  const [trend, setTrend] = useState<TrendPoint[]>([])
  const [topRisky, setTopRisky] = useState<TopRiskyUser[]>([])
  const [history, setHistory] = useState<HistoryItem[]>([])
  const [error, setError] = useState<string | null>(null)
  const role = getUserRole()

  const loadData = async () => {
    setLoading(true)
    setError(null)
    
    try {
      const [statsRes, trendRes, topRes, historyRes] = await Promise.all([
        getRealStats(),
        getTrend(7),
        getTopRisky(5),
        getHistorySummary(10),
      ])
      
      setStats(statsRes.data)
      setTrend(trendRes.data)
      setTopRisky(topRes.data)
      setHistory(historyRes.data)
    } catch (err) {
      setError('Не удалось загрузить данные')
      console.error(err)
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

  if (!stats || stats.total_analyses === 0) {
    return (
      <div>
        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
          <h2>📊 Дашборд</h2>
          <Button icon={<ReloadOutlined />} onClick={loadData}>
            Обновить
          </Button>
        </div>
        <Alert
          message="Нет данных"
          description="Загрузите данные для анализа или создайте демо-анализ"
          type="info"
          showIcon
        />
      </div>
    )
  }

  const cards = [
    {
      title: 'Всего анализов',
      value: stats.total_analyses,
      icon: <ClockCircleOutlined />,
      color: '#1890ff',
    },
    {
      title: 'Всего сообщений',
      value: stats.total_messages,
      icon: <MessageOutlined />,
      color: '#52c41a',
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
  ]

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
        <h2>📊 Дашборд</h2>
        <Button icon={<ReloadOutlined />} onClick={loadData}>
          Обновить
        </Button>
      </div>

      <Row gutter={[16, 16]}>
        {cards.map((card, index) => (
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

      <Row gutter={[16, 16]} style={{ marginTop: 16 }}>
        <Col xs={24} lg={12}>
          <TrendChart data={trend} loading={loading} />
        </Col>
        <Col xs={24} lg={12}>
          <RiskDistribution
            high={stats.high_risk_count}
            medium={stats.medium_risk_count}
            low={stats.low_risk_count}
            loading={loading}
          />
        </Col>
      </Row>

      {/* Топ сотрудников — показываем только для ADMIN и MANAGER */}
      {(role === 'admin' || role === 'manager') && topRisky.length > 0 && (
        <Row gutter={[16, 16]} style={{ marginTop: 16 }}>
          <Col span={24}>
            <Card title="🔥 Топ сотрудников с высоким риском">
              <Row gutter={[16, 16]}>
                {topRisky.map((user) => (
                  <Col xs={24} sm={12} lg={8} key={user.user_id}>
                    <Card
                      size="small"
                      style={{
                        background: user.risk_score > 0.6 ? '#fff1f0' : '#f6ffed',
                        border: `1px solid ${user.risk_score > 0.6 ? '#ffa39e' : '#b7eb8f'}`,
                      }}
                    >
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                        <div>
                          <div style={{ fontWeight: 500 }}>{user.user_id}</div>
                          <div style={{ fontSize: 12, color: '#666' }}>
                            {user.total_messages} сообщений
                          </div>
                        </div>
                        <Tag color={user.risk_score > 0.6 ? 'error' : 'success'}>
                          {(user.risk_score * 100).toFixed(0)}%
                        </Tag>
                      </div>
                    </Card>
                  </Col>
                ))}
              </Row>
            </Card>
          </Col>
        </Row>
      )}

      {/* Для HR и EMPLOYEE показываем сообщение */}
      {(role === 'hr' || role === 'employee') && (
        <Row style={{ marginTop: 16 }}>
          <Col span={24}>
            <Alert
              message="ℹ️ Доступ к конкретным сотрудникам ограничен"
              description="Вы видите только общую статистику. Для просмотра деталей обратитесь к администратору."
              type="info"
              showIcon
            />
          </Col>
        </Row>
      )}

      {history.length > 0 && (
        <Row style={{ marginTop: 16 }}>
          <Col span={24}>
            <Card title="📋 История анализов">
              <Row gutter={[16, 16]}>
                {history.map((item) => (
                  <Col xs={24} sm={12} lg={6} key={item.id}>
                    <Card size="small">
                      <div style={{ fontSize: 12, color: '#666' }}>{item.date}</div>
                      <div style={{ fontWeight: 500, fontSize: 18 }}>
                        {(item.avg_risk * 100).toFixed(0)}%
                      </div>
                      <div style={{ fontSize: 12, color: '#666' }}>
                        {item.total_users} сотрудников, {item.total_messages} сообщений
                      </div>
                      {item.high_risk_count > 0 && (
                        <Tag color="error" style={{ marginTop: 4 }}>
                          Высокий риск: {item.high_risk_count}
                        </Tag>
                      )}
                    </Card>
                  </Col>
                ))}
              </Row>
            </Card>
          </Col>
        </Row>
      )}
    </div>
  )
}

export default DashboardPage
