import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import * as authApi from '@/api/auth'
import type { UserInfo } from '@/api/auth'
import router from '@/router'

const TOKEN_KEY = 'seeai_token'
const USER_KEY = 'seeai_user'

function readToken(): string {
  return localStorage.getItem(TOKEN_KEY) || ''
}
function writeToken(t: string) {
  localStorage.setItem(TOKEN_KEY, t)
}
function clearToken() {
  localStorage.removeItem(TOKEN_KEY)
}

function readUser(): UserInfo | null {
  const raw = localStorage.getItem(USER_KEY)
  if (!raw) return null
  try {
    return JSON.parse(raw) as UserInfo
  } catch {
    return null
  }
}
function writeUser(u: UserInfo) {
  localStorage.setItem(USER_KEY, JSON.stringify(u))
}
function clearUser() {
  localStorage.removeItem(USER_KEY)
}

export const useUserStore = defineStore('user', () => {
  const token = ref<string>(readToken())
  const user = ref<UserInfo | null>(readUser())

  const isLogin = computed(() => !!token.value && !!user.value)

  function setAuth(accessToken: string, userInfo: UserInfo) {
    token.value = accessToken
    user.value = userInfo
    writeToken(accessToken)
    writeUser(userInfo)
  }

  function logout() {
    token.value = ''
    user.value = null
    clearToken()
    clearUser()
  }

  async function login(username: string, password: string) {
    const res = await authApi.login(username, password)
    setAuth(res.access_token, res.user)
    return res.user
  }

  async function register(data: {
    username: string
    email: string
    password: string
    nickname?: string
    bio?: string
  }) {
    const res = await authApi.register(data)
    setAuth(res.access_token, res.user)
    return res.user
  }

  async function fetchCurrentUser() {
    if (!token.value) return null
    try {
      const u = await authApi.getCurrentUser()
      user.value = u
      writeUser(u)
      return u
    } catch {
      logout()
      return null
    }
  }

  async function updateProfile(data: { nickname?: string; bio?: string; avatar?: string }) {
    if (!isLogin.value) return
    const u = await authApi.updateCurrentUser(data)
    user.value = u
    writeUser(u)
    return u
  }

  return {
    token,
    user,
    isLogin,
    login,
    register,
    logout,
    fetchCurrentUser,
    updateProfile,
    setAuth,
  }
})
