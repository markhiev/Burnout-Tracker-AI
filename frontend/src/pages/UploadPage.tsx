import { useState } from 'react'
import { Card, Upload, Button, Alert, Progress, Table, Tag, Space, message } from 'antd'
import { InboxOutlined, UploadOutlined, FileTextOutlined } from '@ant-design/icons'
import type { UploadFile, UploadProps } from 'antd/es/upload/interface'
import { analyzeMessages } from '../api/client'
import type { UserRiskAnalysis } from '../types'
import { AdminOrHROnly } from '../components/Common/AccessControl'

const { Dragger } = Upload

const UploadPage: React.FC = () => {
  const [fileList, setFileList] = useState<UploadFile[]>([])
  const [loading, setLoading] = useState(false)
  const [progress, setProgress] = useState(0)
  const [results, setResults] = useState<UserRiskAnalysis[] | null>(null)
  const [error, setError] = useState<string | null>(null)

  const handleUpload = async () => {
    if (fileList.length === 0) {
      message.error('Выберите файл')
      return
    }

    try {
      setLoading(true)
      setError(null)
      setProgress(10)

      const file = fileList[0]
      const content = await file.originFileObj?.text()
      
      if (!content) {
        throw new Error('Не удалось прочитать файл')
      }
      
      const messages = JSON.parse(content)

      if (!Array.isArray(messages)) {
        throw new Error('Файл должен содержать массив сообщений')
      }

      setProgress(50)

      const response = await analyzeMessages(messages)
      
      setProgress(90)
      
      if (response.success) {
        setResults(response.results)
        setProgress(100)
        message.success(`Анализ завершен: ${response.results.length} сотрудников`)
      } else {
        throw new Error(response.error || 'Ошибка анализа')
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Неизвестная ошибка')
      message.error('Ошибка при анализе')
    } finally {
      setLoading(false)
    }
  }

  const columns = [
    {
      title: 'Сотрудник',
      dataIndex: 'user_id',
      key: 'user_id',
      width: 200,
    },
    {
      title: 'Риск',
      dataIndex: 'risk_score',
      key: 'risk_score',
      render: (score: number) => (
        <span style={{ 
          color: score > 0.6 ? '#ff4d4f' : score > 0.3 ? '#faad14' : '#52c41a',
          fontWeight: 500,
        }}>
          {(score * 100).toFixed(0)}%
        </span>
      ),
    },
    {
      title: 'Уровень',
      dataIndex: 'level',
      key: 'level',
      render: (level: string) => {
        const colors = {
          low: 'success',
          medium: 'warning',
          high: 'error',
        }
        const labels = {
          low: 'Низкий',
          medium: 'Средний',
          high: 'Высокий',
        }
        return <Tag color={colors[level as keyof typeof colors]}>{labels[level as keyof typeof labels]}</Tag>
      },
    },
    {
      title: 'Сообщений',
      dataIndex: 'total_messages',
      key: 'total_messages',
      width: 100,
    },
    {
      title: 'Стресс',
      dataIndex: ['breakdown', 'stress_score'],
      key: 'stress_score',
      render: (score: number) => <span>{(score * 100).toFixed(0)}%</span>,
    },
    {
      title: 'Тональность',
      dataIndex: ['breakdown', 'sentiment_risk'],
      key: 'sentiment_risk',
      render: (score: number) => <span>{(score * 100).toFixed(0)}%</span>,
    },
  ]

  const uploadProps: UploadProps = {
    name: 'file',
    multiple: false,
    accept: '.json',
    fileList,
    onChange: ({ fileList: newFileList }) => {
      setFileList(newFileList as UploadFile[])
      setResults(null)
      setError(null)
      setProgress(0)
    },
    beforeUpload: (file: File) => {
      const isValid = file.type === 'application/json' || file.name.endsWith('.json')
      if (!isValid) {
        message.error('Можно загружать только JSON файлы')
        return false
      }
      const isLessThan5MB = file.size / 1024 / 1024 < 5
      if (!isLessThan5MB) {
        message.error('Файл должен быть меньше 5MB')
        return false
      }
      return false
    },
  }

  return (
    <AdminOrHROnly>
      <div>
        <h2>📤 Загрузка данных</h2>
        <p style={{ color: '#666', marginBottom: 24 }}>
          Загрузите JSON-файл с сообщениями из чатов для анализа
        </p>

        <Card>
          <Space direction="vertical" size="large" style={{ width: '100%' }}>
            <Dragger {...uploadProps}>
              <p className="ant-upload-drag-icon">
                <InboxOutlined />
              </p>
              <p className="ant-upload-text">Нажмите или перетащите файл</p>
              <p className="ant-upload-hint">Поддерживаются JSON файлы размером до 5MB</p>
            </Dragger>

            {fileList.length > 0 && (
              <div>
                <div style={{ marginBottom: 8 }}>
                  <FileTextOutlined /> {fileList[0].name}
                </div>
                <Button
                  type="primary"
                  icon={<UploadOutlined />}
                  onClick={handleUpload}
                  loading={loading}
                >
                  Анализировать
                </Button>
              </div>
            )}

            {loading && (
              <div>
                <Progress percent={progress} status="active" />
                <div style={{ color: '#666' }}>
                  {progress < 50 ? 'Подготовка данных...' : 'Анализ сообщений...'}
                </div>
              </div>
            )}

            {error && (
              <Alert
                message="Ошибка"
                description={error}
                type="error"
                showIcon
                closable
                onClose={() => setError(null)}
              />
            )}

            {results && results.length > 0 && (
              <div>
                <Alert
                  message={`✅ Проанализировано ${results.length} сотрудников`}
                  type="success"
                  showIcon
                  style={{ marginBottom: 16 }}
                />
                <Table
                  columns={columns}
                  dataSource={results}
                  rowKey="user_id"
                  pagination={false}
                  size="small"
                  scroll={{ x: true }}
                />
              </div>
            )}
          </Space>
        </Card>
      </div>
    </AdminOrHROnly>
  )
}

export default UploadPage
