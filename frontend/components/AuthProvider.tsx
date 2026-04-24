'use client'

import { createContext, useContext, useEffect, useState } from 'react'

type AuthState = { authenticated: boolean; role?: string }

const AuthContext = createContext<{ auth: AuthState; logout: () => void }>({ auth: { authenticated: false }, logout: () => {} })

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [auth, setAuth] = useState<AuthState>({ authenticated: false })

  useEffect(() => {
    const token = localStorage.getItem('access_token')
    const role = localStorage.getItem('role') || undefined
    setAuth({ authenticated: !!token, role })
  }, [])

  const logout = () => {
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
    localStorage.removeItem('role')
    setAuth({ authenticated: false })
    window.location.href = '/login'
  }

  return <AuthContext.Provider value={{ auth, logout }}>{children}</AuthContext.Provider>
}

export function useAuth() {
  return useContext(AuthContext)
}
