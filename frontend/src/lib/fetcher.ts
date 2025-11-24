async function fetcher(URL: string) {
  try {
    const response = await fetch(URL)

    if (!response.ok) {
      throw new Error('Failed to fetch')
    }

    const data = await response.json()

    return data
  } catch (error) {
    console.log(error)
    return null
  }
}

export { fetcher }
