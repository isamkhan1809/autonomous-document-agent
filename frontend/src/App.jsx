import { useState, useCallback } from 'react'
import DropZone from './components/DropZone'
import AgentPipeline from './components/AgentPipeline'
import ExtractedData from './components/ExtractedData'

export default function App() {
  const [steps, setSteps] = useState([])
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [filename, setFilename] = useState(null)

  const processFile = useCallback(async (file) => {
    setLoading(true)
    setSteps([])
    setResult(null)
    setError(null)
    setFilename(file.name)

    const formData = new FormData()
    formData.append('file', file)

    try {
      const response = await fetch('/process', { method: 'POST', body: formData })
      const reader = response.body.getReader()
      const decoder = new TextDecoder()
      let buffer = ''

      while (true) {
        const { done, value } = await reader.read()
        if (done) break
        buffer += decoder.decode(value, { stream: true })
        const events = buffer.split('\n\n')
        buffer = events.pop()

        for (const event of events) {
          const lines = event.split('\n')
          const eventType = lines.find(l => l.startsWith('event:'))?.replace('event: ', '')
          const dataLine = lines.find(l => l.startsWith('data:'))?.replace('data: ', '')
          if (!eventType || !dataLine) continue
          const data = JSON.parse(dataLine)

          if (eventType === 'step') {
            setSteps(prev => {
              const existing = prev.findIndex(s => s.agent === data.agent)
              if (existing >= 0) {
                const updated = [...prev]
                updated[existing] = data
                return updated
              }
              return [...prev, data]
            })
          } else if (eventType === 'complete') {
            setResult(data)
            setLoading(false)
          } else if (eventType === 'error') {
            setError(data.message)
            setLoading(false)
          }
        }
      }
    } catch (e) {
      setError(e.message)
      setLoading(false)
    }
  }, [])

  return (
    <div className="min-h-screen bg-[#0d1117] text-gray-100">
      <header className="border-b border-gray-800 px-6 py-4">
        <div className="max-w-6xl mx-auto flex items-center gap-3">
          <span className="text-2xl">🤖</span>
          <div>
            <h1 className="text-xl font-bold text-white">Autonomous Document Agent</h1>
            <p className="text-xs text-gray-500">Classify · Extract · Validate · Route</p>
          </div>
        </div>
      </header>

      <main className="max-w-6xl mx-auto px-6 py-8 space-y-8">
        <DropZone onFile={processFile} loading={loading} />

        {(steps.length > 0 || result) && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="bg-gray-900 border border-gray-800 rounded-xl p-6">
              <AgentPipeline steps={steps} />
            </div>
            <div className="bg-gray-900 border border-gray-800 rounded-xl p-6">
              {result ? (
                <ExtractedData result={result} />
              ) : (
                <div className="flex items-center justify-center h-full text-gray-600">
                  <div className="text-center">
                    <div className="text-4xl mb-2 animate-pulse">⟳</div>
                    <p>Processing {filename}...</p>
                  </div>
                </div>
              )}
            </div>
          </div>
        )}

        {error && (
          <div className="bg-red-500/10 border border-red-500/30 rounded-xl p-4 text-red-400">
            ✗ {error}
          </div>
        )}
      </main>
    </div>
  )
}
