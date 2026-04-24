import './globals.css'
import { AuthProvider } from '@/components/AuthProvider'
import Navbar from '@/components/Navbar'

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang='en'>
      <body>
        <AuthProvider>
          <Navbar />
          <main className='p-4 max-w-6xl mx-auto'>{children}</main>
        </AuthProvider>
      </body>
    </html>
  )
}
