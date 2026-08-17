import { createRouter, createWebHistory, RouteRecordRaw } from 'vue-router'
import { useUserStore } from '@/stores/user'

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'Home',
    component: () => import('@/views/HomeView.vue'),
    meta: { title: 'SeeAI 创客社区' },
  },
  {
    path: '/works',
    name: 'Works',
    component: () => import('@/views/WorksView.vue'),
    meta: { title: '作品广场' },
  },
  {
    path: '/works/:id',
    name: 'WorkDetail',
    component: () => import('@/views/WorkDetailView.vue'),
    meta: { title: '作品详情' },
  },
  {
    path: '/upload',
    name: 'UploadWork',
    component: () => import('@/views/UploadWorkView.vue'),
    meta: { title: '发布作品', requiresAuth: true },
  },
  {
    path: '/my-works',
    name: 'MyWorks',
    component: () => import('@/views/MyWorksView.vue'),
    meta: { title: '我的作品', requiresAuth: true },
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/LoginView.vue'),
    meta: { title: '登录' },
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/RegisterView.vue'),
    meta: { title: '注册' },
  },
  {
    path: '/profile',
    name: 'Profile',
    component: () => import('@/views/ProfileView.vue'),
    meta: { title: '个人中心', requiresAuth: true },
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: () => import('@/views/NotFoundView.vue'),
    meta: { title: '页面不存在' },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior() {
    return { top: 0 }
  },
})

router.beforeEach(async (to, _from, next) => {
  const userStore = useUserStore()

  // 设置标题
  if (to.meta.title) {
    document.title = `${to.meta.title} · SeeAI 创客社区`
  }

  const requiresAuth = to.meta.requiresAuth as boolean | undefined
  if (requiresAuth && !userStore.isLogin) {
    next({ path: '/login', query: { redirect: to.fullPath } })
    return
  }

  // 已登录用户访问登录/注册页直接跳首页
  if ((to.name === 'Login' || to.name === 'Register') && userStore.isLogin) {
    next('/')
    return
  }

  next()
})

export default router
