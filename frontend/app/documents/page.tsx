'use client'

import { useEffect, useState } from 'react'
import api from '@/lib/api'

export default function DocumentsPage() {
  const [docs, setDocs] = useState<any[]>([])
  const [file, setFile] = useState<File | null>(null)

  const load = () => api.get('/documents').then((r) => setDocs(r.data)).catch(() => setDocs([]))
  useEffect(() => { load() }, [])

  const upload = async () => {
    if (!file) return
    const form = new FormData()
    form.append('file', file)
    await api.post('/documents/upload', form)
    setFile(null)
    load()
  }

  return (
    <div>
      <h1 className='text-2xl font-bold mb-4'>Documents</h1>
      <div className='bg-white border rounded p-4 space-y-3'>
        <input type='file' onChange={(e) => setFile(e.target.files?.[0] || null)} />
        <button onClick={upload} className='bg-blue-600 text-white px-3 py-2 rounded'>Upload PDF/Image</button>
        <ul className='list-disc pl-6'>{docs.map((d) => <li key={d.id}>{d.filename}</li>)}</ul>
      </div>
    </div>
  )
}
