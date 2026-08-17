import { useState, useRef, useEffect } from 'react'
import { Card, Input, Button, Avatar, Spin, Tag, Space, Alert, List } from 'antd'
import { 
  SendOutlined, 
  RobotOutlined, 
  UserOutlined, 
  LoadingOutlined,
  ClockCircleOutlined,
  SmileOutlined,
  FrownOutlined,
  MehOutlined
} from '@ant-design/icons'
import { sendChatMessage } from '../api/client'

interface Message {
  id: string
  type: 'user' | 'bot'
  text: string
  timestamp: string
  analysis?: any
}

const ChatPage: React.FC = () => {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: '1',
      type: 'bot',
      text: '👋 Привет! Я AI-ассистент. Расскажи, как ты себя чувствуешь? Я помогу тебе разобраться в эмоциях и дам полезные советы.',
      timestamp: new Date().toISOString()
    }
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const messagesEndRef = useRef<HTMLDivElement>(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const handleSend = async () => {
    if (!input.trim()) return

    const userMessage: Message = {
      id: Date.now().toString(),
      type: 'user',
      text: input,
      timestamp: new Date().toISOString()
    }

    setMessages(prev => [...prev, userMessage])
    setInput('')
    setLoading(true)

    try {
      const response = await sendChatMessage(input)
      
      if (response.success) {
        const botMessage: Message = {
          id: (Date.now() + 1).toString(),
          type: 'bot',
          text: response.response_text,
          timestamp: response.timestamp,
          analysis: response.analysis
        }
        setMessages(prev => [...prev, botMessage])
      } else {
        setMessages(prev => [...prev, {
          id: (Date.now() + 1).toString(),
          type: 'bot',
          text: '😔 Извините, произошла ошибка. Попробуйте написать ещё раз.',
          timestamp: new Date().toISOString()
        }])
      }
    } catch (error) {
      setMessages(prev => [...prev, {
        id: (Date.now() + 1).toString(),
        type: 'bot',
        text: '😔 Извините, произошла ошибка. Попробуйте написать ещё раз.',
        timestamp: new Date().toISOString()
      }])
    } finally {
      setLoading(false)
    }
  }

  const getLevelEmoji = (level: string) => {
    switch (level) {
      case 'high': return <FrownOutlined style={{ color: '#ff4d4f' }} />
      case 'medium': return <MehOutlined style={{ color: '#faad14' }} />
      case 'low': return <SmileOutlined style={{ color: '#52c41a' }} />
      default: return <SmileOutlined />
    }
  }

  const getLevelLabel = (level: string) => {
    switch (level) {
      case 'high': return 'Высокий'
      case 'medium': return 'Средний'
      case 'low': return 'Низкий'
      default: return 'Неизвестно'
    }
  }

  const formatTime = (timestamp: string) => {
    return new Date(timestamp).toLocaleTimeString('ru-RU', {
      hour: '2-digit',
      minute: '2-digit'
    })
  }

  return (
    <div style={{ maxWidth: 800, margin: '0 auto', height: 'calc(100vh - 200px)' }}>
      <Card
        title={
          <Space>
            <RobotOutlined style={{ fontSize: 24, color: '#1890ff' }} />
            <span style={{ fontSize: 18, fontWeight: 500 }}>🧠 AI-ассистент</span>
            <Tag color="success" style={{ marginLeft: 8 }}>Online</Tag>
          </Space>
        }
        extra={
          <Space>
            <span style={{ fontSize: 12, color: '#999' }}>
              {messages.filter(m => m.type === 'user').length} сообщений
            </span>
          </Space>
        }
        bodyStyle={{ padding: 0 }}
        style={{ height: '100%', display: 'flex', flexDirection: 'column' }}
      >
        <div style={{ 
          flex: 1, 
          overflowY: 'auto', 
          padding: '16px 24px',
          maxHeight: 'calc(100vh - 340px)'
        }}>
          {messages.map((msg) => (
            <div
              key={msg.id}
              style={{
                display: 'flex',
                flexDirection: msg.type === 'user' ? 'row-reverse' : 'row',
                marginBottom: 16,
              }}
            >
              <Avatar
                icon={msg.type === 'user' ? <UserOutlined /> : <RobotOutlined />}
                style={{
                  background: msg.type === 'user' ? '#1890ff' : '#52c41a',
                  marginLeft: msg.type === 'user' ? 12 : 0,
                  marginRight: msg.type === 'user' ? 0 : 12,
                  flexShrink: 0,
                }}
              />
              <div
                style={{
                  maxWidth: '70%',
                  display: 'flex',
                  flexDirection: 'column',
                  alignItems: msg.type === 'user' ? 'flex-end' : 'flex-start',
                }}
              >
                <div
                  style={{
                    background: msg.type === 'user' ? '#e6f7ff' : '#f6ffed',
                    padding: '10px 16px',
                    borderRadius: 12,
                    borderTopRightRadius: msg.type === 'user' ? 4 : 12,
                    borderTopLeftRadius: msg.type === 'user' ? 12 : 4,
                    border: `1px solid ${msg.type === 'user' ? '#bae7ff' : '#b7eb8f'}`,
                    wordWrap: 'break-word',
                    width: '100%',
                  }}
                >
                  <div style={{ whiteSpace: 'pre-wrap' }}>{msg.text}</div>
                  
                  {msg.analysis && msg.analysis.risk_score !== undefined && (
                    <div style={{ marginTop: 12, paddingTop: 12, borderTop: '1px solid #e8e8e8' }}>
                      <Space wrap>
                        <Tag color={msg.analysis.risk_score > 0.6 ? 'error' : 'success'}>
                          Риск: {(msg.analysis.risk_score * 100).toFixed(0)}%
                        </Tag>
                        <Tag color={msg.analysis.level === 'high' ? 'error' : msg.analysis.level === 'medium' ? 'warning' : 'success'}>
                          {getLevelEmoji(msg.analysis.level)} {getLevelLabel(msg.analysis.level)}
                        </Tag>
                      </Space>
                    </div>
                  )}
                </div>
                <span style={{ fontSize: 11, color: '#999', marginTop: 4 }}>
                  {formatTime(msg.timestamp)}
                </span>
              </div>
            </div>
          ))}

          {loading && (
            <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
              <Avatar icon={<RobotOutlined />} style={{ background: '#52c41a' }} />
              <Spin indicator={<LoadingOutlined style={{ fontSize: 20 }} />} />
              <span style={{ color: '#999' }}>Анализирую...</span>
            </div>
          )}
          
          <div ref={messagesEndRef} />
        </div>

        <div style={{ 
          padding: '12px 24px', 
          borderTop: '1px solid #f0f0f0',
          background: '#fafafa',
          borderRadius: '0 0 8px 8px'
        }}>
          <div style={{ display: 'flex', gap: 8 }}>
            <Input.TextArea
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Напишите, как вы себя чувствуете..."
              autoSize={{ minRows: 1, maxRows: 3 }}
              onPressEnter={(e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault()
                  handleSend()
                }
              }}
              disabled={loading}
              style={{ resize: 'none' }}
            />
            <Button
              type="primary"
              icon={<SendOutlined />}
              onClick={handleSend}
              loading={loading}
              disabled={!input.trim()}
              style={{ height: 'auto', minHeight: 36 }}
            />
          </div>
          <div style={{ marginTop: 6 }}>
            <span style={{ fontSize: 12, color: '#999' }}>
              💡 Напишите что-то вроде: "Я устал", "Мне тревожно", "Всё отлично" или просто поделитесь мыслями
            </span>
          </div>
        </div>
      </Card>
    </div>
  )
}

export default ChatPage
