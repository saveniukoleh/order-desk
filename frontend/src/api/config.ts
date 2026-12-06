const DEFAULT_API_BASE_URL = '/api/v1'

function readApiBaseUrl(): string {
  const configured = import.meta.env.VITE_API_BASE_URL
  if (typeof configured !== 'string') {
    return DEFAULT_API_BASE_URL
  }
  const trimmed = configured.trim().replace(/\/+$/, '')
  return trimmed.length > 0 ? trimmed : DEFAULT_API_BASE_URL
}

export const apiBaseUrl = readApiBaseUrl()
