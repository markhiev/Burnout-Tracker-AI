import React from 'react'
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'
import MainLayout from './components/Layout/MainLayout'
import DashboardPage from './pages/DashboardPage'
import UploadPage from './pages/UploadPage'

function App() {
  return (
    <Router>
      <Toaster position="top-right" />
      <MainLayout>
        <Routes>
          <Route path="/" element={<Navigate to="/dashboard" replace />} />
          <Route path="/dashboard" element={<DashboardPage />} />
          <Route path="/upload" element={<UploadPage />} />
        </Routes>
      </MainLayout>
    </Router>
  )
}

export default App
