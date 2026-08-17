import { useState, useEffect } from 'react'
import { Card, Row, Col, Button, Table, Tag, Space, Select, DatePicker, message, Spin } from 'antd'
import { 
  FilePdfOutlined, 
  FileExcelOutlined, 
  PrinterOutlined,
  DownloadOutlined,
  ReloadOutlined 
} from '@ant-design/icons'
import { getHistorySummary, getRealStats } from '../api/client'
import type { HistoryItem, RealStats } from '../types'

const { RangePicker } = DatePicker

const ReportsPage: React.FC = () => {
  const [loading, setLoading] = useState(false)
  const [history, setHistory] = useState<HistoryItem[]>([])
  const [stats, setStats] = useState<RealStats | null>(null)
  const [filteredData, setFilteredData] = useState<HistoryItem[]>([])

  const loadData = async () => {
    setLoading(true)
    try {
      const [historyRes, statsRes] = await Promise.all([
        getHistorySummary(50),
        getRealStats()
      ])
      
      setHistory(historyRes.data)
      setFilteredData(historyRes.data)
      setStats(statsRes.data)
    } catch (error) {
      message.error('Ошибка загрузки данных')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadData()
  }, [])

  const columns = [
    {
      title: 'Дата',
      dataIndex: 'date',
      key: 'date',
      width: 150,
    },
    {
      title: 'Сотрудников',
      dataIndex: 'total_users',
      key: 'total_users',
      width: 120,
    },
    {
      title: 'Сообщений',
      dataIndex: 'total_messages',
      key: 'total_messages',
      width: 120,
    },
    {
      title: 'Средний риск',
      dataIndex: 'avg_risk',
      key: 'avg_risk',
      render: (risk: number) => (
        <span style={{ 
          color: risk > 0.6 ? '#ff4d4f' : risk > 0.3 ? '#faad14' : '#52c41a',
          fontWeight: 600
        }}>
          {(risk * 100).toFixed(0)}%
        </span>
      ),
    },
    {
      title: 'Уровни риска',
      key: 'levels',
      render: (_, record: HistoryItem) => (
        <Space>
          {record.high_risk_count > 0 && (
            <Tag color="error">Высокий: {record.high_risk_count}</Tag>
          )}
          {record.total_users - record.high_risk_count > 0 && (
            <Tag color="success">Низкий: {record.total_users - record.high_risk_count}</Tag>
          )}
        </Space>
      ),
    },
  ]

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
        <h2>📊 Отчёты</h2>
        <Space>
          <Button icon={<ReloadOutlined />} onClick={loadData}>
            Обновить
          </Button>
          <Button type="primary" icon={<FilePdfOutlined />}>
            PDF
          </Button>
          <Button type="primary" icon={<FileExcelOutlined />} style={{ background: '#52c41a' }}>
            Excel
          </Button>
          <Button icon={<PrinterOutlined />}>
            Печать
          </Button>
        </Space>
      </div>

      {stats && (
        <Row gutter={[16, 16]} style={{ marginBottom: 16 }}>
          <Col span={6}>
            <Card>
              <div style={{ textAlign: 'center' }}>
                <div style={{ color: '#666' }}>Всего анализов</div>
                <div style={{ fontSize: 28, fontWeight: 'bold' }}>{stats.total_analyses}</div>
              </div>
            </Card>
          </Col>
          <Col span={6}>
            <Card>
              <div style={{ textAlign: 'center' }}>
                <div style={{ color: '#666' }}>Всего сообщений</div>
                <div style={{ fontSize: 28, fontWeight: 'bold' }}>{stats.total_messages}</div>
              </div>
            </Card>
          </Col>
          <Col span={6}>
            <Card>
              <div style={{ textAlign: 'center' }}>
                <div style={{ color: '#666' }}>Средний риск</div>
                <div style={{ fontSize: 28, fontWeight: 'bold', color: stats.avg_risk > 0.6 ? '#ff4d4f' : '#52c41a' }}>
                  {(stats.avg_risk * 100).toFixed(0)}%
                </div>
              </div>
            </Card>
          </Col>
          <Col span={6}>
            <Card>
              <div style={{ textAlign: 'center' }}>
                <div style={{ color: '#666' }}>Высокий риск</div>
                <div style={{ fontSize: 28, fontWeight: 'bold', color: '#ff4d4f' }}>
                  {stats.high_risk_count}
                </div>
              </div>
            </Card>
          </Col>
        </Row>
      )}

      <Card style={{ marginBottom: 16 }}>
        <Space wrap>
          <span>Период:</span>
          <RangePicker />
          <span>Уровень риска:</span>
          <Select
            placeholder="Все"
            style={{ width: 150 }}
            options={[
              { value: 'all', label: 'Все' },
              { value: 'high', label: 'Высокий' },
              { value: 'medium', label: 'Средний' },
              { value: 'low', label: 'Низкий' },
            ]}
          />
          <Button type="primary" icon={<DownloadOutlined />}>
            Применить
          </Button>
        </Space>
      </Card>

      <Card>
        <Table
          columns={columns}
          dataSource={filteredData}
          rowKey="id"
          loading={loading}
          pagination={{
            pageSize: 10,
            showSizeChanger: true,
            showTotal: (total) => `Всего ${total} записей`,
          }}
        />
      </Card>
    </div>
  )
}

export default ReportsPage
