import { post, get, put } from './request'

export interface UserInfo {
  id: number
  username: string
  email: string
  nickname?: string
  avatar?: string
  bio?: string
  role: 'admin' | 'user'
  is_active: boolean
  created_at: string
}

export interface LoginResponse {
  access_token: string
  token_type: string
  user: UserInfo
}

export function login(username: string, password: string) {
  const form = new URLSearchParams()
  form.append('username', username)
  form.append('password', password)
  return post<LoginResponse>(
    '/api/auth/login',
    form,
    {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    },
  )
}

export function register(data: {
  username: string
  email: string
  password: string
  nickname?: string
  bio?: string
}) {
  return post<LoginResponse>('/api/auth/register', data)
}

export function getCurrentUser() {
  return get<UserInfo>('/api/auth/me')
}

export function updateCurrentUser(data: {
  nickname?: string
  bio?: string
  avatar?: string
}) {
  return put<UserInfo>('/api/auth/me', data)
}
