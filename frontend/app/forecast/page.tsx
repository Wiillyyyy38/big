'use client'

import { useState } from 'react'
import api from '@/lib/api'

export default function ForecastPage() {
  const [productId, setProductId] = useState('1')
  const [forecast, setForecast] = useState<any[]>([])

  const run = async () => {
    const res = await api.get(`/forecast/${productId}`)
    setForecast(res.data.forecast || [])
  }

  return (
    <div>
      <h1 className='text-2xl font-bold mb-4'>Forecast</h1>
      <div className='bg-white border rounded p-4 space-y-3'>
        <input value={productId} onChange={(e) => setProductId(e.target.value)} className='border rounded px-3 py-2' placeholder='Product ID' />
        <button onClick={run} className='bg-blue-600 text-white px-3 py-2 rounded ml-2'>Run Forecast</button>
        <pre className='text-xs bg-slate-100 p-3 rounded'>{JSON.stringify(forecast, null, 2)}</pre>
      </div>
    </div>
  )
}
