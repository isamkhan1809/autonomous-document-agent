export default function ExtractedData({ result }) {
  if (!result) return null

  return (
    <div className="space-y-4">
      <div className="flex items-center gap-3">
        <span className="px-3 py-1 bg-purple-500/20 text-purple-300 rounded-full text-sm font-medium border border-purple-500/30">
          {result.document_type}
        </span>
        <span className="px-3 py-1 bg-green-500/20 text-green-300 rounded-full text-sm font-medium border border-green-500/30">
          → {result.destination}
        </span>
      </div>

      <div>
        <h3 className="text-sm font-semibold text-gray-400 mb-2 uppercase tracking-wider">Extracted Data</h3>
        <pre className="bg-gray-950 border border-gray-800 rounded-lg p-4 text-xs text-green-300 overflow-auto max-h-64 font-mono">
          {JSON.stringify(result.validated_data, null, 2)}
        </pre>
      </div>

      <div>
        <h3 className="text-sm font-semibold text-gray-400 mb-2 uppercase tracking-wider">Route Output</h3>
        <pre className="bg-gray-950 border border-gray-800 rounded-lg p-4 text-xs text-blue-300 overflow-auto max-h-48 font-mono">
          {JSON.stringify(result.route_output, null, 2)}
        </pre>
      </div>
    </div>
  )
}
