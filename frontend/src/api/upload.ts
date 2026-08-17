import { post } from './request'

export interface UploadResult {
  url: string
  filename: string
  size: number
}

export function uploadImage(file: File, onProgress?: (p: number) => void) {
  const form = new FormData()
  form.append('file', file)
  return post<UploadResult>('/api/upload/image', form, {
    onUploadProgress: (e) => {
      if (onProgress && e.total) {
        onProgress(Math.round((e.loaded * 100) / e.total))
      }
    },
  })
}

export function uploadImages(files: FileList | File[]) {
  const form = new FormData()
  Array.from(files).forEach((f) => form.append('files', f))
  return post<{ count: number; items: UploadResult[] }>('/api/upload/images', form)
}
