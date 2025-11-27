export type ClusterType = {
  name: string,
  num_assignments: number,
  centroids: number[],
  assignments: BlogType[],
  old_assignments: BlogType[][]
}

export type BlogType = {
  _id: string,
  name: string,
  words: number[]
}