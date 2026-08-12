import { ReactNode } from 'react'
import { hasAccess, getUserRole } from '../../utils/roles'
import { Result } from 'antd'

interface AccessControlProps {
  children: ReactNode
  roles: string[]  // Разрешённые роли
  fallback?: ReactNode  // Что показывать, если нет доступа
}

export const AccessControl = ({ 
  children, 
  roles, 
  fallback 
}: AccessControlProps) => {
  const role = getUserRole()
  
  if (hasAccess(roles)) {
    return <>{children}</>
  }
  
  return fallback || (
    <Result
      status="403"
      title="Доступ запрещён"
      subTitle={`У вас недостаточно прав (ваша роль: ${role})`}
    />
  )
}

export const AdminOnly = ({ children }: { children: ReactNode }) => (
  <AccessControl roles={['admin']}>{children}</AccessControl>
)

export const AdminOrHROnly = ({ children }: { children: ReactNode }) => (
  <AccessControl roles={['admin', 'hr']}>{children}</AccessControl>
)

export const ManagerOrHigher = ({ children }: { children: ReactNode }) => (
  <AccessControl roles={['admin', 'hr', 'manager']}>{children}</AccessControl>
)

export const AuthenticatedOnly = ({ children }: { children: ReactNode }) => (
  <AccessControl roles={['admin', 'hr', 'manager', 'employee']}>
    {children}
  </AccessControl>
)
