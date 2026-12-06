import { apiBaseUrl } from './config'

export class ApiError extends Error {
  readonly status: number | null

  constructor(message: string, status: number | null) {
    super(message)
    this.name = 'ApiError'
    this.status = status
  }
}

function requestUrl(path: string): string {
  const suffix = path.startsWith('/') ? path : `/${path}`
  return `${apiBaseUrl}${suffix}`
}

export async function getJson(path: string): Promise<unknown> {
  let response: Response
  try {
    response = await fetch(requestUrl(path), {
      headers: { Accept: 'application/json' },
    })
  } catch {
    throw new ApiError('The backend cannot be reached.', null)
  }

  if (!response.ok) {
    throw new ApiError('The backend cannot be reached.', response.status)
  }

  try {
    return await response.json()
  } catch {
    throw new ApiError(
      'The backend returned an invalid response.',
      response.status,
    )
  }
}
