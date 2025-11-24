import { useEffect, useState } from 'react'
import './App.css'
import { fetcher } from './lib/fetcher'

function App() {
  const [message, setMessage] = useState('')


  const URL = 'http://localhost:8000/'

  useEffect(() => {
    const getData = async () => {
      const result = await fetcher(URL)
      console.log(result)
      
      setMessage(result.message || '')
    }
    getData()
  }, [])

  return (
    <>
      <h1>Ludde</h1>
      <div>Hejsan</div>
      {message}
    </>
  )
}

export default App
