<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'
import { ElMessage } from 'element-plus'

const router = useRouter()
const userStore = useUserStore()

const form = reactive({
  username: '',
  email: '',
  nickname: '',
  password: '',
  confirm: '',
})
const loading = ref(false)
const agree = ref(true)

async function submit() {
  if (!form.username.trim()) return ElMessage.warning('请输入用户名')
  if (form.username.trim().length < 3) return ElMessage.warning('用户名至少 3 位')
  if (!form.email.trim()) return ElMessage.warning('请输入邮箱')
  if (!/^\S+@\S+\.\S+$/.test(form.email)) return ElMessage.warning('邮箱格式不正确')
  if (!form.password) return ElMessage.warning('请输入密码')
  if (form.password.length < 6) return ElMessage.warning('密码至少 6 位')
  if (form.password !== form.confirm) return ElMessage.warning('两次密码输入不一致')
  if (!agree.value) return ElMessage.warning('请先同意用户协议与隐私政策')

  loading.value = true
  try {
    await userStore.register({
      username: form.username.trim(),
      email: form.email.trim(),
      password: form.password,
      nickname: form.nickname.trim() || undefined,
    })
    ElMessage.success('注册成功，欢迎加入 SeeAI！')
    router.replace('/')
  } catch (e: any) {
    // 错误由拦截器提示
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
        <h1>加入 SeeAI</h1>
        <p>创建账号，开始展示你的创客作品</p>
      </div>
      <el-form @submit.prevent="submit" size="large">
        <el-form-item>
          <el-input
            v-model="form.username"
            placeholder="用户名（至少 3 位）"
            prefix-icon="User"
            autocomplete="username"
            maxlength="50"
          />
        </el-form-item>
        <el-form-item>
          <el-input
            v-model="form.email"
            placeholder="邮箱（用于登录与通知）"
            prefix-icon="Message"
            autocomplete="email"
            maxlength="100"
          />
        </el-form-item>
        <el-form-item>
          <el-input
            v-model="form.nickname"
            placeholder="昵称（选填，默认与用户名一致）"
            prefix-icon="Avatar"
            maxlength="50"
          />
        </el-form-item>
        <el-form-item>
          <el-input
            v-model="form.password"
            type="password"
            show-password
            placeholder="密码（至少 6 位）"
            prefix-icon="Lock"
            autocomplete="new-password"
          />
        </el-form-item>
        <el-form-item>
          <el-input
            v-model="form.confirm"
            type="password"
            show-password
            placeholder="确认密码"
            prefix-icon="Lock"
            autocomplete="new-password"
            @keyup.enter="submit"
          />
        </el-form-item>
        <el-form-item>
          <el-checkbox v-model="agree">
            我已阅读并同意
            <span class="link">《用户协议》</span>
            与
            <span class="link">《隐私政策》</span>
          </el-checkbox>
        </el-form-item>
        <el-button
          type="primary"
          class="btn-primary"
          style="width: 100%;"
          :loading="loading"
          @click="submit"
        >
          创建账号
        </el-button>
      </el-form>

      <div class="auth-bottom">
        已有账号？
        <router-link to="/login" class="link">去登录</router-link>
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
  max-width: 460px;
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
  cursor: pointer;
}
.link:hover {
  text-decoration: underline;
}
</style>
