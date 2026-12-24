import { useState } from 'react'
import './App.css'

const API = 'http://127.0.0.1:8000'

function App() {
  const [message, setMessage] = useState('')
  const [result, setResult] = useState(null)
  const [history, setHistory] = useState([])
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  async function loadHistory() {
    const response = await fetch(`${API}/history`)

    if (!response.ok) {
      throw new Error('Could not load history.')
    }

    const data = await response.json()
    setHistory(data)
  }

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
        body: JSON.stringify({ message })
      })

      if (!response.ok) {
        throw new Error('Prediction failed.')
      }

      const data = await response.json()
      setResult(data)

      await loadHistory()
    } catch (err) {
      setError('Could not complete the request. Check the backend.')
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

        <button
          onClick={analyzeMessage}
          disabled={loading}
        >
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

        <button onClick={() => loadHistory().catch(() =>
          setError('Could not load history.')
        )}>
          Refresh History
        </button>

        {history.map((item, index) => (
          <div className="history-item" key={index}>
            <strong>{item.prediction}</strong>
            <p>{item.message}</p>
            <small>{item.timestamp}</small>
          </div>
        ))}
      </section>
    </main>
  )
}

export default App