'use client'

import { useState } from 'react'
import api from '@/lib/api'

export default function PickingPage() {
  const [result, setResult] = useState<any>(null)

  const compute = async () => {
    const payload = {
      start: 'A',
      nodes: ['B', 'C'],
      edges: [
        ['A', 'B', 2],
        ['B', 'C', 3],
        ['A', 'C', 6]
      ]
    }
    const res = await api.post('/picking/optimal', payload)
    setResult(res.data)
  }

  return (
    <div>
      <h1 className='text-2xl font-bold mb-4'>Smart Picking</h1>
      <div className='bg-white border rounded p-4'>
        <button onClick={compute} className='bg-blue-600 text-white px-3 py-2 rounded'>Compute Optimal Route</button>
        {result && <pre className='text-xs mt-3 bg-slate-100 p-3 rounded'>{JSON.stringify(result, null, 2)}</pre>}
      </div>
    </div>
  )
}
