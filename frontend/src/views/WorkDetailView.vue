<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import * as worksApi from '@/api/works'
import type { Work } from '@/api/works'
import { useUserStore } from '@/stores/user'
import { ElMessage, ElMessageBox } from 'element-plus'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const work = ref<Work | null>(null)
const loading = ref(true)
const id = computed(() => Number(route.params.id))
const isAuthor = computed(() => !!work.value && !!userStore.user && work.value.author_id === userStore.user.id)

async function load() {
  loading.value = true
  try {
    work.value = await worksApi.getWork(id.value)
  } finally {
    loading.value = false
  }
}

function formatDate(d: string) {
  const date = new Date(d)
  return date.toLocaleString('zh-CN', { hour12: false })
}

async function handleDelete() {
  if (!work.value) return
  try {
    await ElMessageBox.confirm('确定删除该作品吗？此操作无法恢复。', '危险操作', {
      type: 'error',
      confirmButtonText: '确认删除',
      cancelButtonText: '取消',
    })
    await worksApi.deleteWork(work.value.id)
    ElMessage.success('已删除')
    router.push('/my-works')
  } catch (e: any) {
    if (e !== 'cancel') ElMessage.error('删除失败')
  }
}

// 将 bilibili_embed 原始代码清洗并安全渲染：只允许 iframe
const safeBiliHtml = computed(() => {
  const raw = work.value?.bilibili_embed || ''
  if (!raw) return ''
  const matched = raw.match(/<iframe[\s\S]*?<\/iframe>/i)
  if (matched) {
    // 附加一些安全属性（sandbox 仅允许必要功能）
    return matched[0].replace(
      '<iframe',
      '<iframe allowfullscreen scrolling="no" frameborder="0" sandbox="allow-scripts allow-same-origin allow-popups"',
    )
  }
  return ''
})

onMounted(load)
</script>

<template>
  <div class="container page">
    <el-button link type="primary" @click="router.back()" style="margin-bottom: 16px;">
      <el-icon><ArrowLeft /></el-icon>
      返回列表
    </el-button>

    <el-skeleton v-if="loading" :rows="10" animated />

    <div v-else-if="work" class="detail">
      <header class="detail-head">
        <h1>{{ work.title }}</h1>
        <div class="head-meta">
          <div class="author-card">
            <el-avatar :size="40" :src="work.author?.avatar">
              {{ work.author?.nickname?.[0] || work.author?.username?.[0] || 'U' }}
            </el-avatar>
            <div class="author-info">
              <div class="author-name">
                {{ work.author?.nickname || work.author?.username || '匿名创客' }}
              </div>
              <div class="author-sub">
                发布于 {{ formatDate(work.created_at) }}
                <span v-if="work.updated_at !== work.created_at">
                  · 更新于 {{ formatDate(work.updated_at) }}
                </span>
              </div>
            </div>
          </div>
          <div v-if="isAuthor" class="head-actions">
            <el-button type="primary" @click="router.push(`/upload?edit=${work.id}`)">
              <el-icon><Edit /></el-icon>编辑
            </el-button>
            <el-button type="danger" @click="handleDelete">
              <el-icon><Delete /></el-icon>删除
            </el-button>
          </div>
        </div>
      </header>

      <!-- 封面 / 截图 -->
      <section v-if="work.cover_image || (work.screenshot_urls && work.screenshot_urls.length)" class="gallery">
        <el-image
          v-if="work.cover_image"
          :src="work.cover_image"
          fit="cover"
          :preview-src-list="(work.cover_image ? [work.cover_image] : []).concat(work.screenshot_urls || [])"
          class="cover"
          preview-teleported
        />
        <div v-if="work.screenshot_urls && work.screenshot_urls.length" class="shots">
          <el-image
            v-for="(src, i) in work.screenshot_urls"
            :key="i"
            :src="src"
            fit="cover"
            :preview-src-list="(work.cover_image ? [work.cover_image] : []).concat(work.screenshot_urls || [])"
            :initial-index="(work.cover_image ? 1 : 0) + i"
            class="shot"
            preview-teleported
          />
        </div>
      </section>

      <!-- B站视频 -->
      <section v-if="safeBiliHtml" class="bili-section">
        <h3 class="sec-title">
          <el-icon><VideoCamera /></el-icon>
          作品视频
        </h3>
        <div class="bili-wrap" v-html="safeBiliHtml"></div>
        <p class="bili-tip">
          * 视频来源于用户提供的 B 站分享代码，点击视频可跳转至 B 站播放页。
        </p>
      </section>

      <!-- 作品介绍 -->
      <section class="desc-section">
        <h3 class="sec-title">
          <el-icon><Document /></el-icon>
          作品介绍
        </h3>
        <div class="desc-content">
          <p v-for="(p, i) in work.description.split('\n')" :key="i">{{ p }}</p>
        </div>
      </section>
    </div>

    <el-empty v-else description="作品不存在或已被删除" />
  </div>
</template>

<style scoped>
.detail {
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 36px 44px;
}
.detail-head {
  margin-bottom: 28px;
  padding-bottom: 24px;
  border-bottom: 1px solid var(--border);
}
.detail-head h1 {
  font-size: 30px;
  font-weight: 800;
  margin: 0 0 16px;
  line-height: 1.3;
}
.head-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
}
.author-card {
  display: flex;
  align-items: center;
  gap: 12px;
}
.author-name {
  font-weight: 600;
  color: var(--text);
  margin-bottom: 2px;
}
.author-sub {
  font-size: 12px;
  color: var(--text-light);
}
.head-actions {
  display: flex;
  gap: 8px;
}

.gallery {
  margin-bottom: 28px;
}
.cover {
  width: 100%;
  border-radius: 12px;
  overflow: hidden;
  max-height: 520px;
  margin-bottom: 12px;
}
.shots {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 10px;
}
.shot {
  width: 100%;
  aspect-ratio: 4 / 3;
  border-radius: 8px;
  overflow: hidden;
}

.sec-title {
  font-size: 16px;
  font-weight: 700;
  margin: 0 0 14px;
  display: flex;
  align-items: center;
  gap: 8px;
  color: var(--text);
}
.sec-title .el-icon {
  color: var(--primary);
}

.bili-section {
  margin-bottom: 28px;
  padding: 20px;
  background: #f9fafb;
  border-radius: 12px;
}
.bili-wrap {
  position: relative;
  width: 100%;
  padding-top: 56.25%;
  background: #000;
  border-radius: 8px;
  overflow: hidden;
}
.bili-wrap :deep(iframe) {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}
.bili-tip {
  margin: 10px 0 0;
  font-size: 12px;
  color: var(--text-light);
}

.desc-section {
  margin-top: 12px;
}
.desc-content {
  line-height: 1.9;
  font-size: 15px;
  color: #374151;
  white-space: pre-wrap;
}
.desc-content p {
  margin: 0 0 10px;
}

@media (max-width: 768px) {
  .detail {
    padding: 20px;
  }
  .detail-head h1 {
    font-size: 22px;
  }
  .shots {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>
