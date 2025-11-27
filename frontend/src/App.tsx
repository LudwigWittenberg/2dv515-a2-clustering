import { useEffect, useState } from 'react'
import { fetcher } from './lib/fetcher'
import { Cluster } from './components/Cluster'
import type { ClusterType } from './types'

function App() {
  const [data, setData] = useState<ClusterType[] | null>(null)
  const [isLoading, setIsLoading] = useState(true)

  const URL = 'http://localhost:8000/api/blogs'
  // const URL = 'http://backend:8000/api/blogs'

  useEffect(() => {
    const getData = async () => {
      const result = await fetcher(URL)

      setData(result)
      setIsLoading(false)
    }
    getData()
  }, [])

  return (
    <>
      <h1 className="center title">2d515 Assignment 2</h1>
      {isLoading ? (
        <div className="center">
          <h1>Loading...</h1>
        </div>
      ) : (
        Array.isArray(data) && data.map((cluster: ClusterType, idx: number) => <Cluster key={idx} cluster={cluster} />)
      )}
    </>
  )
}

export default App
