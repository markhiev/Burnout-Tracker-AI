// Получение роли пользователя
export const getUserRole = (): string => {
  try {
    const user = JSON.parse(localStorage.getItem('user') || '{}')
    return user.role || 'employee'
  } catch {
    return 'employee'
  }
}

// Получение информации о пользователе
export const getUser = () => {
  try {
    return JSON.parse(localStorage.getItem('user') || '{}')
  } catch {
    return {}
  }
}

// Проверка доступа
export const hasAccess = (requiredRole: string[]): boolean => {
  const role = getUserRole()
  return requiredRole.includes(role)
}

// Проверка на администратора
export const isAdmin = (): boolean => {
  return getUserRole() === 'admin'
}

// Проверка на HR
export const isHR = (): boolean => {
  return getUserRole() === 'hr'
}

// Проверка на руководителя
export const isManager = (): boolean => {
  return getUserRole() === 'manager'
}

// Проверка на сотрудника
export const isEmployee = (): boolean => {
  return getUserRole() === 'employee'
}

// Получение названия роли на русском
export const getRoleLabel = (role: string): string => {
  const labels = {
    admin: '🔑 Администратор',
    hr: '👤 HR-специалист',
    manager: '👔 Руководитель',
    employee: '👤 Сотрудник'
  }
  return labels[role as keyof typeof labels] || role
}
