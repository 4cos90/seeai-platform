<script setup lang="ts">
import { useRouter } from 'vue-router'
const router = useRouter()
</script>

<template>
  <div class="container page" style="text-align: center;">
    <div class="nf-card">
      <div class="nf-code">404</div>
      <h1>页面不存在</h1>
      <p>你访问的页面可能已被删除、移动，或者根本不存在。</p>
      <div class="nf-actions">
        <el-button @click="router.back()">返回上一页</el-button>
        <el-button class="btn-primary" @click="router.push('/')">返回首页</el-button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.nf-card {
  padding: 80px 20px;
  max-width: 560px;
  margin: 40px auto;
}
.nf-code {
  font-size: 120px;
  font-weight: 900;
  background: linear-gradient(135deg, var(--primary), var(--accent));
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  line-height: 1;
  margin-bottom: 20px;
}
h1 {
  font-size: 28px;
  margin: 0 0 10px;
}
p {
  color: var(--text-light);
  margin: 0 0 32px;
}
.nf-actions {
  display: flex;
  gap: 12px;
  justify-content: center;
}
</style>
