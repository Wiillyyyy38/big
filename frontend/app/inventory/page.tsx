'use client'

import { useEffect, useState } from 'react'
import api from '@/lib/api'

export default function InventoryPage() {
  const [rows, setRows] = useState<any[]>([])
  useEffect(() => { api.get('/inventory').then((r) => setRows(r.data)).catch(() => setRows([])) }, [])

  const exportFile = async () => {
    const res = await api.post('/inventory/export', {}, { responseType: 'blob' })
    const url = URL.createObjectURL(res.data)
    const a = document.createElement('a')
    a.href = url
    a.download = 'inventory.xlsx'
    a.click()
  }

  return (
    <div>
      <h1 className='text-2xl font-bold mb-4'>Inventory</h1>
      <button onClick={exportFile} className='bg-emerald-600 text-white px-3 py-2 rounded mb-3'>Export Excel</button>
      <div className='bg-white border rounded p-4 overflow-auto'>
        <table className='w-full text-sm'><thead><tr><th>ID</th><th>Product</th><th>Qty</th><th>Alert</th></tr></thead>
          <tbody>{rows.map((r) => <tr key={r.id}><td>{r.id}</td><td>{r.product_id}</td><td>{r.quantity}</td><td>{r.min_stock_alert ? '⚠️' : 'OK'}</td></tr>)}</tbody>
        </table>
      </div>
    </div>
  )
}
