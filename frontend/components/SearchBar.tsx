'use client'

import { useState } from 'react'
import api from '@/lib/api'

export default function SearchBar() {
  const [q, setQ] = useState('')
  const [results, setResults] = useState<any>(null)

  const runSearch = async () => {
    if (!q.trim()) return
    const res = await api.get(`/search?q=${encodeURIComponent(q)}`)
    setResults(res.data)
  }

  return (
    <div className='w-full max-w-2xl'>
      <div className='flex gap-2'>
        <input value={q} onChange={(e) => setQ(e.target.value)} placeholder='Semantic search...' className='w-full border rounded px-3 py-2' />
        <button onClick={runSearch} className='bg-blue-600 text-white px-4 rounded'>Search</button>
      </div>
      {results && (
        <div className='mt-2 text-sm bg-white border rounded p-3'>
          <div><b>Products:</b> {results.products.join(', ') || 'None'}</div>
          <div><b>Documents:</b> {results.documents.join(', ') || 'None'}</div>
        </div>
      )}
    </div>
  )
}
