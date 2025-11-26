import type { ClusterType, BlogType } from '../types'
import { useState } from 'react'

function Cluster(cluster: { cluster: ClusterType }) {
  const [isOpen, setIsOpen] = useState(false)
  const CLUSTER = cluster.cluster

  const toggleOpen = () => {
    setIsOpen(!isOpen)
  }

  return (
    <div className="cluster" onClick={toggleOpen}>
      <table>
        <thead>
          {isOpen ? <th>📂 Cluster {CLUSTER.name}</th> : <th>📁 Cluster {CLUSTER.name}</th>}
          <th>{CLUSTER.num_assignments} blog posts</th>
        </thead>
        {isOpen && (
          <tbody>
            {CLUSTER.assignments.map((blog: BlogType, idx) => (
              <tr key={idx}>
                <td colSpan={2}>{blog.name}</td>
              </tr>
            ))}
          </tbody>
        )}
      </table>
    </div>
  )
}

export { Cluster }
