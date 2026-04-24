'use client'

import { useState } from 'react'
import { useRouter } from 'next/navigation'
import api from '@/lib/api'

export default function LoginPage() {
  const router = useRouter()
  const [companyName, setCompanyName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')

  const submit = async (e: React.FormEvent) => {
    e.preventDefault()
    const res = await api.post('/auth/login', { company_name: companyName, email, password })
    localStorage.setItem('access_token', res.data.access_token)
    localStorage.setItem('refresh_token', res.data.refresh_token)
    const payload = JSON.parse(atob(res.data.access_token.split('.')[1]))
    localStorage.setItem('role', payload.role)
    router.push('/dashboard')
  }

  return (
    <div className='min-h-[80vh] flex items-center justify-center'>
      <form className='bg-white border rounded-lg p-6 w-full max-w-md space-y-3' onSubmit={submit}>
        <img src='/stockly-logo.svg' alt='Stockly Logo' className='h-12 mx-auto' />
        <h1 className='text-xl font-semibold text-center'>Stockly Login</h1>
        <input className='w-full border rounded px-3 py-2' placeholder='Company' value={companyName} onChange={(e) => setCompanyName(e.target.value)} />
        <input className='w-full border rounded px-3 py-2' placeholder='Email' value={email} onChange={(e) => setEmail(e.target.value)} />
        <input type='password' className='w-full border rounded px-3 py-2' placeholder='Password' value={password} onChange={(e) => setPassword(e.target.value)} />
        <button className='w-full bg-blue-600 text-white py-2 rounded'>Login</button>
      </form>
    </div>
  )
}
