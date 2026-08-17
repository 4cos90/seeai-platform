<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { ElMessageBox } from 'element-plus'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()

const isLogin = computed(() => userStore.isLogin)
const user = computed(() => userStore.user)

const navLinks = [
  { name: 'Home', path: '/', label: '首页' },
  { name: 'Works', path: '/works', label: '作品广场' },
]

function goLogin() {
  router.push({ path: '/login', query: { redirect: route.fullPath } })
}

function goRegister() {
  router.push('/register')
}

function goProfile() {
  router.push('/profile')
}

function goUpload() {
  router.push('/upload')
}

function goMyWorks() {
  router.push('/my-works')
}

async function handleLogout() {
  try {
    await ElMessageBox.confirm('确定要退出登录吗？', '提示', {
      type: 'warning',
      confirmButtonText: '退出',
      cancelButtonText: '取消',
    })
    userStore.logout()
    router.push('/')
  } catch {
    // 用户取消
  }
}

onMounted(() => {
  if (userStore.isLogin && !userStore.user) {
    userStore.fetchCurrentUser()
  }
})
</script>

<template>
  <el-container class="layout">
    <!-- 顶部导航 -->
    <header class="nav-header">
      <div class="container nav-inner">
        <router-link to="/" class="logo">
          <span class="logo-icon">S</span>
          <span class="logo-text">SeeAI <em>创客社区</em></span>
        </router-link>

        <nav class="nav-links">
          <router-link
            v-for="item in navLinks"
            :key="item.name"
            :to="item.path"
            class="nav-link"
            :class="{ active: route.path === item.path || route.path.startsWith(item.path + '/') }"
          >
            {{ item.label }}
          </router-link>
        </nav>

        <div class="nav-actions">
          <template v-if="isLogin">
            <el-button class="btn-primary" @click="goUpload">
              <el-icon><Plus /></el-icon>
              发布作品
            </el-button>
            <el-dropdown trigger="click" @command="(cmd) => cmd === 'logout' && handleLogout()">
              <div class="user-entry">
                <el-avatar :size="34" :src="user?.avatar">
                  {{ user?.nickname?.[0] || user?.username?.[0] || 'U' }}
                </el-avatar>
                <span class="username">{{ user?.nickname || user?.username }}</span>
              </div>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item @click="goProfile">个人中心</el-dropdown-item>
                  <el-dropdown-item @click="goMyWorks">我的作品</el-dropdown-item>
                  <el-dropdown-item divided command="logout">退出登录</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </template>
          <template v-else>
            <el-button @click="goLogin">登录</el-button>
            <el-button class="btn-primary" @click="goRegister">注册</el-button>
          </template>
        </div>
      </div>
    </header>

    <!-- 主体 -->
    <el-main class="layout-main">
      <router-view v-slot="{ Component, route: routeVal }">
        <transition name="fade" mode="out-in">
          <component :is="Component" :key="routeVal.fullPath" />
        </transition>
      </router-view>
    </el-main>

    <!-- 底部 -->
    <footer class="footer">
      <div class="container footer-inner">
        <div class="footer-left">
          <p class="brand">SeeAI 创客社区</p>
          <p class="slogan">让创意被看见，让热爱有回响 · 每一个创客都值得被尊敬</p>
        </div>
        <div class="footer-right">
          <p>© {{ new Date().getFullYear() }} SeeAI Community. All rights reserved.</p>
        </div>
      </div>
    </footer>
  </el-container>
</template>

<style scoped>
.layout {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

.nav-header {
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: saturate(180%) blur(12px);
  border-bottom: 1px solid var(--border);
  position: sticky;
  top: 0;
  z-index: 100;
}

.nav-inner {
  height: 68px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
}

.logo {
  display: flex;
  align-items: center;
  gap: 10px;
  font-weight: 800;
}
.logo-icon {
  width: 36px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 10px;
  background: linear-gradient(135deg, var(--primary), var(--accent));
  color: #fff;
  font-size: 18px;
  font-weight: 900;
}
.logo-text {
  font-size: 18px;
  color: var(--text);
}
.logo-text em {
  font-style: normal;
  font-weight: 500;
  color: var(--text-light);
  font-size: 13px;
  margin-left: 4px;
}

.nav-links {
  display: flex;
  gap: 8px;
  flex: 1;
  justify-content: center;
}
.nav-link {
  padding: 8px 16px;
  border-radius: 8px;
  color: var(--text-light);
  font-weight: 500;
  transition: all 0.2s;
}
.nav-link:hover {
  color: var(--primary);
  background: rgba(99, 102, 241, 0.08);
}
.nav-link.active {
  color: var(--primary);
  background: rgba(99, 102, 241, 0.12);
}

.nav-actions {
  display: flex;
  align-items: center;
  gap: 12px;
}

.user-entry {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 4px 12px 4px 4px;
  border-radius: 999px;
  background: rgba(99, 102, 241, 0.06);
  cursor: pointer;
  transition: all 0.2s;
}
.user-entry:hover {
  background: rgba(99, 102, 241, 0.12);
}
.username {
  font-size: 14px;
  color: var(--text);
  max-width: 100px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.layout-main {
  flex: 1;
  padding: 0 !important;
}

.footer {
  background: #111827;
  color: #9ca3af;
  padding: 36px 0 28px;
  margin-top: 48px;
}
.footer-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  flex-wrap: wrap;
}
.brand {
  color: #fff;
  font-size: 18px;
  font-weight: 700;
  margin: 0 0 8px;
}
.slogan {
  margin: 0;
  font-size: 13px;
  color: #6b7280;
}
.footer-right p {
  margin: 0;
  font-size: 13px;
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

@media (max-width: 768px) {
  .nav-links {
    display: none;
  }
  .username {
    display: none;
  }
}
</style>
