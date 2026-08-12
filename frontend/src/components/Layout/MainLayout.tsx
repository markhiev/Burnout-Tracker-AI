import { useState } from 'react'
import { Layout as AntLayout, Menu, Dropdown, Space, Avatar } from 'antd'
import {
  DashboardOutlined,
  UploadOutlined,
  BarChartOutlined,
  MessageOutlined,
  UserOutlined,
  LogoutOutlined,
  SettingOutlined,
  TeamOutlined,
} from '@ant-design/icons'
import { useNavigate, useLocation } from 'react-router-dom'
import { logout } from '../../api/client'
import { getUserRole, getRoleLabel, isAdmin, isHR, isManager } from '../../utils/roles'

const { Header, Content, Footer, Sider } = AntLayout

interface MainLayoutProps {
  children: React.ReactNode
}

const MainLayout: React.FC<MainLayoutProps> = ({ children }) => {
  const [collapsed, setCollapsed] = useState(false)
  const navigate = useNavigate()
  const location = useLocation()
  const role = getUserRole()
  const roleLabel = getRoleLabel(role)

  const getMenuItems = () => {
    const items = [
      {
        key: '/dashboard',
        icon: <DashboardOutlined />,
        label: 'Дашборд',
      },
      {
        key: '/chat',
        icon: <MessageOutlined />,
        label: 'AI-чат',
      },
    ]

    // Только для HR и ADMIN
    if (isHR() || isAdmin()) {
      items.push({
        key: '/upload',
        icon: <UploadOutlined />,
        label: 'Загрузка данных',
      })
      items.push({
        key: '/reports',
        icon: <BarChartOutlined />,
        label: 'Отчёты',
      })
    }

    // Только для ADMIN
    if (isAdmin()) {
      items.push({
        key: '/users',
        icon: <TeamOutlined />,
        label: 'Пользователи',
      })
      items.push({
        key: '/settings',
        icon: <SettingOutlined />,
        label: 'Настройки',
      })
    }

    return items
  }

  const userMenuItems = [
    {
      key: 'profile',
      icon: <UserOutlined />,
      label: `Профиль (${roleLabel})`,
    },
    {
      type: 'divider',
    },
    {
      key: 'logout',
      icon: <LogoutOutlined />,
      label: 'Выйти',
      danger: true,
      onClick: logout,
    },
  ]

  return (
    <AntLayout style={{ minHeight: '100vh' }}>
      <Sider
        collapsible
        collapsed={collapsed}
        onCollapse={setCollapsed}
        width={240}
        style={{ background: '#001529' }}
      >
        <div style={{
          height: 64,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          color: 'white',
          fontSize: 18,
          fontWeight: 'bold',
          background: 'rgba(255,255,255,0.05)',
        }}>
          {!collapsed ? '🧠 Burnout AI' : '🧠'}
        </div>
        <Menu
          theme="dark"
          mode="inline"
          selectedKeys={[location.pathname]}
          items={getMenuItems()}
          onClick={({ key }) => navigate(key)}
        />
      </Sider>
      
      <AntLayout>
        <Header style={{
          padding: '0 24px',
          background: '#fff',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          boxShadow: '0 1px 4px rgba(0,0,0,0.08)',
        }}>
          <span style={{ fontSize: 16, fontWeight: 500 }}>
            Панель управления
            <span style={{ fontSize: 12, color: '#999', marginLeft: 12 }}>
              {roleLabel}
            </span>
          </span>
          
          <Dropdown menu={{ items: userMenuItems }} placement="bottomRight">
            <Avatar style={{ background: '#1890ff', cursor: 'pointer' }} icon={<UserOutlined />} />
          </Dropdown>
        </Header>
        
        <Content style={{
          margin: '24px 16px',
          padding: 24,
          minHeight: 280,
          background: '#fff',
          borderRadius: 8,
        }}>
          {children}
        </Content>
        
        <Footer style={{ textAlign: 'center' }}>
          Burnout Tracker AI ©2026 — Сделано с заботой о людях
        </Footer>
      </AntLayout>
    </AntLayout>
  )
}

export default MainLayout
