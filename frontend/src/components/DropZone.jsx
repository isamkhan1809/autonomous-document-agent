import { useDropzone } from 'react-dropzone'

export default function DropZone({ onFile, loading }) {
  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    accept: { 'application/pdf': ['.pdf'], 'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'], 'text/plain': ['.txt'] },
    maxFiles: 1,
    onDrop: (files) => files[0] && onFile(files[0]),
    disabled: loading,
  })

  return (
    <div
      {...getRootProps()}
      className={`border-2 border-dashed rounded-xl p-12 text-center cursor-pointer transition-all duration-300
        ${isDragActive ? 'border-purple-500 bg-purple-500/10' : 'border-gray-600 hover:border-purple-500/60 hover:bg-purple-500/5'}
        ${loading ? 'opacity-50 cursor-not-allowed' : ''}`}
    >
      <input {...getInputProps()} />
      <div className="text-5xl mb-4">📄</div>
      <p className="text-lg font-semibold text-gray-200 mb-2">
        {isDragActive ? 'Drop it here...' : 'Drag & drop a document'}
      </p>
      <p className="text-sm text-gray-500">PDF, DOCX, or TXT — invoices, contracts, receipts, reports</p>
    </div>
  )
}
