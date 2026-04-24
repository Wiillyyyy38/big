'use client'

import { Line } from 'react-chartjs-2'
import { Chart as ChartJS, CategoryScale, LinearScale, PointElement, LineElement, Tooltip, Legend } from 'chart.js'
import SearchBar from '@/components/SearchBar'

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Tooltip, Legend)

export default function DashboardPage() {
  const data = {
    labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
    datasets: [{ label: 'Stock Trend', data: [120, 115, 132, 128, 140, 150, 146], borderColor: '#2563eb' }]
  }

  return (
    <div className='space-y-6'>
      <h1 className='text-2xl font-bold'>Dashboard</h1>
      <SearchBar />
      <div className='bg-white border p-4 rounded'><Line data={data} /></div>
      <div className='grid md:grid-cols-2 gap-4'>
        <div className='bg-white border p-4 rounded'>Inventory by product (with filters)</div>
        <div className='bg-white border p-4 rounded'>Warehouse occupancy map</div>
      </div>
    </div>
  )
}
