<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { ElMessage } from 'element-plus'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()

const form = reactive({
  username: '',
  password: '',
})
const loading = ref(false)
const remember = ref(true)

async function submit() {
  if (!form.username.trim()) return ElMessage.warning('请输入用户名或邮箱')
  if (!form.password) return ElMessage.warning('请输入密码')
  loading.value = true
  try {
    await userStore.login(form.username.trim(), form.password)
    ElMessage.success('登录成功')
    const raw = (route.query.redirect as string) || '/'
    // 防止 redirect 指向登录/注册页造成循环跳转
    const redirect = raw === '/login' || raw === '/register' ? '/' : raw
    router.replace(redirect)
  } catch (e: any) {
    // 错误拦截器已提示
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="auth-page">
    <div class="auth-card">
      <div class="auth-brand">
        <div class="logo-big">S</div>
        <h1>欢迎回来</h1>
        <p>登录 SeeAI 创客社区，探索作品与生态</p>
      </div>
      <el-form @submit.prevent="submit" size="large">
        <el-form-item>
          <el-input
            v-model="form.username"
            placeholder="用户名 / 邮箱"
            prefix-icon="User"
            autocomplete="username"
          />
        </el-form-item>
        <el-form-item>
          <el-input
            v-model="form.password"
            type="password"
            show-password
            placeholder="请输入密码"
            prefix-icon="Lock"
            autocomplete="current-password"
            @keyup.enter="submit"
          />
        </el-form-item>
        <el-form-item>
          <el-checkbox v-model="remember" label="记住登录状态" />
        </el-form-item>
        <el-button
          type="primary"
          class="btn-primary"
          style="width: 100%;"
          :loading="loading"
          @click="submit"
        >
          登录
        </el-button>
      </el-form>

      <div class="auth-bottom">
        还没有账号？
        <router-link to="/register" class="link">立即注册</router-link>
      </div>
    </div>
  </div>
</template>

<style scoped>
.auth-page {
  min-height: calc(100vh - 280px);
  padding: 48px 20px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.auth-card {
  width: 100%;
  max-width: 420px;
  background: #fff;
  border-radius: 20px;
  padding: 40px 36px;
  border: 1px solid var(--border);
  box-shadow: 0 30px 60px -30px rgba(99, 102, 241, 0.25);
}
.auth-brand {
  text-align: center;
  margin-bottom: 28px;
}
.logo-big {
  width: 64px;
  height: 64px;
  border-radius: 18px;
  background: linear-gradient(135deg, var(--primary), var(--accent));
  color: #fff;
  font-size: 30px;
  font-weight: 900;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 16px;
}
.auth-brand h1 {
  margin: 0 0 6px;
  font-size: 24px;
  font-weight: 800;
}
.auth-brand p {
  margin: 0;
  color: var(--text-light);
  font-size: 13px;
}
.auth-bottom {
  text-align: center;
  margin-top: 20px;
  color: var(--text-light);
  font-size: 14px;
}
.link {
  color: var(--primary);
  font-weight: 600;
  margin-left: 4px;
}
.link:hover {
  text-decoration: underline;
}
</style>
