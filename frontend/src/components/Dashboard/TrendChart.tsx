import { Card } from 'antd'
import { Line } from '@ant-design/plots'
import type { TrendPoint } from '../../types'

interface TrendChartProps {
  data: TrendPoint[]
  loading?: boolean
}

const TrendChart: React.FC<TrendChartProps> = ({ data, loading }) => {
  if (!data || data.length === 0) {
    return (
      <Card title="📈 Тренд риска" loading={loading}>
        <div style={{ textAlign: 'center', color: '#999', padding: '20px 0' }}>
          Нет данных для отображения
        </div>
      </Card>
    )
  }

  const config = {
    data,
    xField: 'date',
    yField: 'avg_risk',
    label: {
      style: {
        fill: '#666',
      },
    },
    point: {
      size: 5,
      shape: 'diamond',
    },
    tooltip: {
      formatter: (datum: any) => ({
        name: 'Средний риск',
        value: `${(datum.avg_risk * 100).toFixed(0)}%`,
      }),
    },
    color: '#1890ff',
    yAxis: {
      label: {
        formatter: (v: string) => `${(parseFloat(v) * 100).toFixed(0)}%`,
      },
    },
  }

  return (
    <Card title="📈 Тренд риска" loading={loading}>
      <Line {...config} height={250} />
    </Card>
  )
}

export default TrendChart
