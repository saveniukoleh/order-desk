import { ApiError, getJson } from './client'

export type HealthStatus = {
  status: 'ok'
}

export async function fetchHealth(): Promise<HealthStatus> {
  const body = await getJson('/health/')
  if (!isHealthOk(body)) {
    throw new ApiError('The backend returned an invalid response.', null)
  }
  return { status: 'ok' }
}

function isHealthOk(body: unknown): body is HealthStatus {
  return (
    typeof body === 'object' &&
    body !== null &&
    'status' in body &&
    body.status === 'ok'
  )
}
