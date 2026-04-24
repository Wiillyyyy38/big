'use client'

import { useEffect, useState } from 'react'
import api from '@/lib/api'

export default function UsersPage() {
  const [users, setUsers] = useState<any[]>([])

  useEffect(() => {
    api.get('/users').then((r) => setUsers(r.data)).catch(() => setUsers([]))
  }, [])

  return (
    <div>
      <h1 className='text-2xl font-bold mb-4'>Users (Admin)</h1>
      <div className='bg-white border rounded p-4'>
        <button className='mb-3 px-3 py-2 rounded bg-blue-600 text-white'>Create User</button>
        <table className='w-full text-sm'>
          <thead><tr><th>Email</th><th>Name</th><th>Role</th></tr></thead>
          <tbody>{users.map((u) => <tr key={u.id}><td>{u.email}</td><td>{u.full_name}</td><td>{u.role_id}</td></tr>)}</tbody>
        </table>
      </div>
    </div>
  )
}
