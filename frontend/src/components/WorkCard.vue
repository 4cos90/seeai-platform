<script setup lang="ts">
import type { Work } from '@/api/works'
import { useRouter } from 'vue-router'

const props = defineProps<{ work: Work }>()
const router = useRouter()

function goDetail() {
  router.push(`/works/${props.work.id}`)
}

function formatDate(d: string) {
  const date = new Date(d)
  return date.toLocaleDateString('zh-CN')
}
</script>

<template>
  <div class="work-card card" @click="goDetail">
    <div class="cover">
      <img v-if="work.cover_image" :src="work.cover_image" :alt="work.title" />
      <div v-else class="cover-placeholder">
        <el-icon :size="48" color="#9ca3af"><Picture /></el-icon>
      </div>
    </div>
    <div class="info">
      <h3 class="title text-ellipsis">{{ work.title }}</h3>
      <p class="desc text-ellipsis-2">{{ work.description }}</p>
      <div class="meta">
        <div class="author">
          <el-avatar :size="24" :src="work.author?.avatar">
            {{ work.author?.nickname?.[0] || work.author?.username?.[0] || 'U' }}
          </el-avatar>
          <span>{{ work.author?.nickname || work.author?.username || '匿名创客' }}</span>
        </div>
        <span class="date">{{ formatDate(work.created_at) }}</span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.work-card {
  cursor: pointer;
  display: flex;
  flex-direction: column;
  height: 100%;
}
.cover {
  width: 100%;
  aspect-ratio: 16 / 9;
  background: #f3f4f6;
  overflow: hidden;
}
.cover img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.4s;
}
.work-card:hover .cover img {
  transform: scale(1.05);
}
.cover-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}
.info {
  padding: 16px 18px 18px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  flex: 1;
}
.title {
  font-size: 16px;
  font-weight: 700;
  margin: 0;
  color: var(--text);
}
.desc {
  font-size: 13px;
  color: var(--text-light);
  line-height: 1.6;
  margin: 0;
  min-height: 42px;
}
.meta {
  margin-top: auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 12px;
  color: var(--text-light);
  padding-top: 8px;
  border-top: 1px dashed var(--border);
}
.author {
  display: flex;
  align-items: center;
  gap: 6px;
}
</style>
