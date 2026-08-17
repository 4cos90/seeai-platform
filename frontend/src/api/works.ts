import { get, post, put, del } from './request'
import type { UserInfo } from './auth'

export interface Work {
  id: number
  title: string
  description: string
  cover_image?: string
  screenshot_urls?: string[]
  bilibili_embed?: string
  author_id: number
  author?: UserInfo
  created_at: string
  updated_at: string
}

export interface WorkListResponse {
  total: number
  items: Work[]
}

export function listWorks(params: {
  page?: number
  page_size?: number
  keyword?: string
  author_id?: number
}) {
  return get<WorkListResponse>('/api/works', params)
}

export function getWork(id: number) {
  return get<Work>(`/api/works/${id}`)
}

export function createWork(data: {
  title: string
  description: string
  cover_image?: string
  screenshot_urls?: string[]
  bilibili_embed?: string
}) {
  return post<Work>('/api/works', data)
}

export function updateWork(
  id: number,
  data: {
    title?: string
    description?: string
    cover_image?: string
    screenshot_urls?: string[]
    bilibili_embed?: string
  },
) {
  return put<Work>(`/api/works/${id}`, data)
}

export function deleteWork(id: number) {
  return del<void>(`/api/works/${id}`)
}
