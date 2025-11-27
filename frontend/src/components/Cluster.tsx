import type { ClusterType, BlogType } from '../types'
import { useState } from 'react'

function Cluster(cluster: { cluster: ClusterType }) {
  const [isOpen, setIsOpen] = useState(false)
  const CLUSTER = cluster.cluster

  return (
    <div className="cluster">
      <table>
        <thead onClick={() => setIsOpen(!isOpen)}>
          {isOpen ? <th>📂 Cluster {CLUSTER.name}</th> : <th>📁 Cluster {CLUSTER.name}</th>}
          <th>{CLUSTER.num_assignments} blog posts</th>
        </thead>
        {isOpen && (
          <tbody>
            {CLUSTER.assignments.map((blog: BlogType, idx) => (
              <tr key={idx}>
                <td colSpan={2}>📄 {blog.name}</td>
              </tr>
            ))}
            {CLUSTER.old_assignments.map((blogs, index) => (
              <tr key={`old-${index}`}>
                <td colSpan={2}>
                  Previous {index + 1} - {blogs.length} blog posts
                </td>
              </tr>
            ))}
          </tbody>
        )}
      </table>
    </div>
  )
}

export { Cluster }
