import type { Assignments } from '../types/index'

function Blog(blog: Assignments) {
  return (
    <>
      <span>|</span>
      <span>|- {blog.name}</span>
    </>
  )
}

export { Blog }
