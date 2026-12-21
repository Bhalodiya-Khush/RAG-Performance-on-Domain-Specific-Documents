import { useEffect, useState } from 'react'
import Navbar from './components/Navbar'
import Home from './pages/Home'
import api from './services/api'

export default function App() {
  const [healthStatus, setHealthStatus] = useState('checking')

  useEffect(() => {
    api.get('/health')
      .then(() => setHealthStatus('connected'))
      .catch(() => setHealthStatus('disconnected'))
  }, [])

  return (
    <>
      <Navbar />
      <Home healthStatus={healthStatus} />
    </>
  )
}
