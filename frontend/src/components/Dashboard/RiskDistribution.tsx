import { Card, Row, Col, Progress, Space, Tag } from 'antd'

interface RiskDistributionProps {
  high: number
  medium: number
  low: number
  loading?: boolean
}

const RiskDistribution: React.FC<RiskDistributionProps> = ({ high, medium, low, loading }) => {
  const total = high + medium + low

  if (total === 0) {
    return (
      <Card title="🎯 Распределение риска" loading={loading}>
        <div style={{ textAlign: 'center', color: '#999', padding: '20px 0' }}>
          Нет данных о сотрудниках
        </div>
      </Card>
    )
  }

  const highPercent = (high / total) * 100
  const mediumPercent = (medium / total) * 100
  const lowPercent = (low / total) * 100

  return (
    <Card title="🎯 Распределение риска" loading={loading}>
      <Space direction="vertical" size="middle" style={{ width: '100%' }}>
        <div>
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <span><Tag color="error">Высокий</Tag></span>
            <span>{high} ({highPercent.toFixed(0)}%)</span>
          </div>
          <Progress percent={highPercent} status="exception" strokeColor="#ff4d4f" showInfo={false} />
        </div>
        
        <div>
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <span><Tag color="warning">Средний</Tag></span>
            <span>{medium} ({mediumPercent.toFixed(0)}%)</span>
          </div>
          <Progress percent={mediumPercent} strokeColor="#faad14" showInfo={false} />
        </div>
        
        <div>
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <span><Tag color="success">Низкий</Tag></span>
            <span>{low} ({lowPercent.toFixed(0)}%)</span>
          </div>
          <Progress percent={lowPercent} strokeColor="#52c41a" showInfo={false} />
        </div>
      </Space>
    </Card>
  )
}

export default RiskDistribution
