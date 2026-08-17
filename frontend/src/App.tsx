import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'
import MainLayout from './components/Layout/MainLayout'
import DashboardPage from './pages/DashboardPage'
import UploadPage from './pages/UploadPage'
import LoginPage from './pages/LoginPage'
import ReportsPage from './pages/ReportsPage'
import ChatPage from './pages/ChatPage'
import UsersPage from './pages/UsersPage'

const PrivateRoute = ({ children }: { children: JSX.Element }) => {
  const token = localStorage.getItem('token')
  if (!token) return <Navigate to="/login" replace />
  return children
}

function App() {
  return (
    <Router>
      <Toaster position="top-right" />
      <Routes>
        <Route path="/login" element={<LoginPage />} />
        <Route path="/" element={<Navigate to="/dashboard" replace />} />
        <Route path="/dashboard" element={
          <PrivateRoute>
            <MainLayout>
              <DashboardPage />
            </MainLayout>
          </PrivateRoute>
        } />
        <Route path="/upload" element={
          <PrivateRoute>
            <MainLayout>
              <UploadPage />
            </MainLayout>
          </PrivateRoute>
        } />
        <Route path="/reports" element={
          <PrivateRoute>
            <MainLayout>
              <ReportsPage />
            </MainLayout>
          </PrivateRoute>
        } />
        <Route path="/chat" element={
          <PrivateRoute>
            <MainLayout>
              <ChatPage />
            </MainLayout>
          </PrivateRoute>
        } />
        <Route path="/users" element={
          <PrivateRoute>
            <MainLayout>
              <UsersPage />
            </MainLayout>
          </PrivateRoute>
        } />
      </Routes>
    </Router>
  )
}

export default App
