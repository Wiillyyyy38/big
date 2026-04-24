'use client'

import Link from 'next/link'
import { useAuth } from './AuthProvider'

const links = ['dashboard', 'users', 'inventory', 'documents', 'slotting', 'forecast', 'picking']

export default function Navbar() {
  const { auth, logout } = useAuth()
  if (!auth.authenticated) return null

  return (
    <nav className='bg-white border-b border-slate-200 p-3 flex flex-wrap items-center gap-4'>
      <img src='/stockly-logo.svg' alt='Stockly Logo' className='h-8 w-auto' />
      {links.map((l) => (
        <Link key={l} href={`/${l}`} className='text-sm font-medium hover:text-blue-600 capitalize'>
          {l}
        </Link>
      ))}
      <button onClick={logout} className='ml-auto bg-slate-900 text-white text-sm px-3 py-1 rounded'>Logout</button>
    </nav>
  )
}
