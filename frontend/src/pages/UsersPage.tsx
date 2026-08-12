import { useState, useEffect } from 'react'
import { Table, Tag, Button, Space, Modal, Select, message, Spin } from 'antd'
import { UserOutlined, ReloadOutlined, EditOutlined } from '@ant-design/icons'
import { getUsers, updateUserRole } from '../api/client'
import { AdminOnly } from '../components/Common/AccessControl'

interface User {
  id: number
  username: string
  email: string
  role: string
  is_active: boolean
  created_at: string
}

const UsersPage: React.FC = () => {
  const [users, setUsers] = useState<User[]>([])
  const [loading, setLoading] = useState(false)
  const [editModal, setEditModal] = useState<{ visible: boolean; user: User | null }>({
    visible: false,
    user: null,
  })

  const loadUsers = async () => {
    setLoading(true)
    try {
      const response = await getUsers()
      if (response.success) {
        setUsers(response.data)
      }
    } catch (error) {
      message.error('Ошибка загрузки пользователей')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadUsers()
  }, [])

  const handleRoleChange = async (userId: number, newRole: string) => {
    try {
      await updateUserRole(userId, newRole)
      message.success('Роль обновлена')
      loadUsers()
      setEditModal({ visible: false, user: null })
    } catch (error) {
      message.error('Ошибка обновления роли')
    }
  }

  const columns = [
    {
      title: 'ID',
      dataIndex: 'id',
      key: 'id',
      width: 60,
    },
    {
      title: 'Имя пользователя',
      dataIndex: 'username',
      key: 'username',
    },
    {
      title: 'Email',
      dataIndex: 'email',
      key: 'email',
    },
    {
      title: 'Роль',
      dataIndex: 'role',
      key: 'role',
      render: (role: string) => {
        const colors = {
          admin: 'red',
          hr: 'orange',
          manager: 'blue',
          employee: 'green',
        }
        const labels = {
          admin: '🔑 Администратор',
          hr: '👤 HR',
          manager: '👔 Руководитель',
          employee: '👤 Сотрудник',
        }
        return <Tag color={colors[role as keyof typeof colors]}>{labels[role as keyof typeof labels]}</Tag>
      },
    },
    {
      title: 'Статус',
      dataIndex: 'is_active',
      key: 'is_active',
      render: (isActive: boolean) => (
        <Tag color={isActive ? 'success' : 'error'}>
          {isActive ? 'Активен' : 'Неактивен'}
        </Tag>
      ),
    },
    {
      title: 'Дата создания',
      dataIndex: 'created_at',
      key: 'created_at',
      render: (date: string) => new Date(date).toLocaleDateString('ru-RU'),
    },
    {
      title: 'Действия',
      key: 'actions',
      render: (_: any, record: User) => (
        <Button
          size="small"
          icon={<EditOutlined />}
          onClick={() => setEditModal({ visible: true, user: record })}
        >
          Изменить роль
        </Button>
      ),
    },
  ]

  return (
    <AdminOnly>
      <div>
        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
          <h2>👥 Управление пользователями</h2>
          <Button icon={<ReloadOutlined />} onClick={loadUsers}>
            Обновить
          </Button>
        </div>

        <Table
          columns={columns}
          dataSource={users}
          rowKey="id"
          loading={loading}
          pagination={{ pageSize: 10 }}
        />

        <Modal
          title="Изменение роли"
          open={editModal.visible}
          onCancel={() => setEditModal({ visible: false, user: null })}
          footer={null}
        >
          {editModal.user && (
            <div>
              <p>
                <strong>Пользователь:</strong> {editModal.user.username}
              </p>
              <p>
                <strong>Текущая роль:</strong> {editModal.user.role}
              </p>
              <Select
                defaultValue={editModal.user.role}
                style={{ width: '100%', marginTop: 16 }}
                onChange={(value) => handleRoleChange(editModal.user!.id, value)}
                options={[
                  { value: 'admin', label: '🔑 Администратор' },
                  { value: 'hr', label: '👤 HR' },
                  { value: 'manager', label: '👔 Руководитель' },
                  { value: 'employee', label: '👤 Сотрудник' },
                ]}
              />
            </div>
          )}
        </Modal>
      </div>
    </AdminOnly>
  )
}

export default UsersPage
