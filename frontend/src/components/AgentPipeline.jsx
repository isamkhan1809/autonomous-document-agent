const STATUS_ICONS = {
  running: '⟳',
  complete: '✓',
  warning: '⚠',
  error: '✗',
  pending: '○',
}

const STATUS_COLORS = {
  running: 'text-blue-400 animate-pulse',
  complete: 'text-green-400',
  warning: 'text-yellow-400',
  error: 'text-red-400',
  pending: 'text-gray-600',
}

export default function AgentPipeline({ steps }) {
  const agents = [
    'Document Loader',
    'Classifier Agent',
    'Extractor Agent',
    'Validator Agent',
    'Router Agent',
  ]

  return (
    <div className="space-y-3">
      <h2 className="text-lg font-semibold text-purple-400 mb-4">Agent Pipeline</h2>
      {agents.map((agent) => {
        const step = steps.find((s) => s.agent === agent)
        const status = step?.status || 'pending'
        return (
          <div key={agent} className="flex items-start gap-3 p-3 rounded-lg bg-gray-900/50 border border-gray-800">
            <span className={`text-lg font-mono mt-0.5 ${STATUS_COLORS[status]}`}>
              {STATUS_ICONS[status]}
            </span>
            <div className="flex-1 min-w-0">
              <p className="font-medium text-gray-200 text-sm">{agent}</p>
              {step?.message && (
                <p className="text-xs text-gray-500 mt-0.5 truncate">{step.message}</p>
              )}
            </div>
            <span className={`text-xs font-mono uppercase ${STATUS_COLORS[status]}`}>{status}</span>
          </div>
        )
      })}
    </div>
  )
}
