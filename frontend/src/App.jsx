import { useEffect, useState } from 'react'
import './App.css'

const API = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8001'

function App() {
  const [message, setMessage] = useState('')
  const [result, setResult] = useState(null)
  const [history, setHistory] = useState([])
  const [error, setError] = useState('')
  const [historyError, setHistoryError] = useState('')
  const [loading, setLoading] = useState(false)

  async function loadHistory() {
    try {
      const response = await fetch(`${API}/history`)

      if (!response.ok) {
        throw new Error('Could not load history.')
      }

      const data = await response.json()

      if (!Array.isArray(data)) {
        throw new Error('Invalid history response.')
      }

      setHistory(data)
      setHistoryError('')
    } catch (err) {
      setHistoryError('Could not load history. Check the backend.')
    }
  }

  useEffect(() => {
    loadHistory()
  }, [])

  async function analyzeMessage() {
    if (!message.trim()) {
      setError('Please enter a message.')
      return
    }

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await fetch(`${API}/predict`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ message: message.trim() })
      })

      if (!response.ok) {
        throw new Error('Prediction failed.')
      }

      const data = await response.json()
      setResult(data)

      await loadHistory()
    } catch (err) {
      setError('Could not analyze the message. Check the backend.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="dashboard">
      <header>
        <h1>🛡️ WhatsApp Scam Guard</h1>
        <p>AI-powered message safety detection</p>
      </header>

      <section className="panel">
        <h2>Analyze a Message</h2>

        <textarea
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          placeholder="Paste a message here..."
          maxLength={5000}
        />

        <button onClick={analyzeMessage} disabled={loading}>
          {loading ? 'Analyzing...' : 'Analyze Message'}
        </button>

        {error && <p className="error">{error}</p>}
      </section>

      {result && (
        <section className="panel">
          <h2>Detection Result</h2>

          <div className={`verdict ${result.prediction.toLowerCase()}`}>
            {result.prediction}
          </div>

          <p>
            <strong>Reason:</strong> {result.reason}
          </p>

          <p>
            <strong>Method:</strong> {result.method}
          </p>

          <p>
            <strong>Model confidence:</strong>{' '}
            {result.confidence == null
              ? 'Not applicable'
              : `${result.confidence}%`}
          </p>
        </section>
      )}

      <section className="panel">
        <h2>Recent History</h2>

        <button onClick={loadHistory}>Refresh History</button>

        {historyError && <p className="error">{historyError}</p>}

        {!historyError && history.length === 0 && (
          <p>No saved messages yet.</p>
        )}

        {history.map((item, index) => (
          <div className="history-item" key={index}>
            <strong>{item.verdict}</strong>
            <p>{item.message}</p>
            <small>{item.timestamp}</small>
          </div>
        ))}
      </section>
    </main>
  )
}

export default App