<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import * as worksApi from '@/api/works'
import type { Work } from '@/api/works'
import WorkCard from '@/components/WorkCard.vue'
import { useUserStore } from '@/stores/user'
import { useRouter } from 'vue-router'

const router = useRouter()
const userStore = useUserStore()
const works = ref<Work[]>([])
const total = ref(0)
const loading = ref(false)
const page = ref(1)
const pageSize = ref(12)

const authorId = computed(() => userStore.user?.id)

async function load() {
  if (!authorId.value) return
  loading.value = true
  try {
    const res = await worksApi.listWorks({
      page: page.value,
      page_size: pageSize.value,
      author_id: authorId.value,
    })
    works.value = res.items
    total.value = res.total
  } finally {
    loading.value = false
  }
}

function handlePage(p: number) {
  page.value = p
  load()
}

function goEdit(id: number) {
  router.push(`/upload?edit=${id}`)
}

onMounted(load)
</script>

<template>
  <div class="container page">
    <div class="page-head">
      <div>
        <h1>我的作品</h1>
        <p class="page-sub">管理你发布过的所有作品</p>
      </div>
      <el-button class="btn-primary" @click="router.push('/upload')">
        <el-icon><Plus /></el-icon>
        发布新作品
      </el-button>
    </div>

    <el-skeleton v-if="loading && works.length === 0" :rows="6" animated />

    <div v-else class="works-grid">
      <div v-for="item in works" :key="item.id" class="work-wrap">
        <WorkCard :work="item" />
        <div class="ops">
          <el-button type="primary" size="small" link @click.stop="goEdit(item.id)">
            编辑
          </el-button>
          <el-button type="primary" size="small" link @click.stop="router.push(`/works/${item.id}`)">
            查看
          </el-button>
        </div>
      </div>
      <el-empty
        v-if="works.length === 0"
        description="你还没有发布过作品，快去发布第一个吧！"
      >
        <el-button class="btn-primary" @click="router.push('/upload')">发布作品</el-button>
      </el-empty>
    </div>

    <div v-if="total > 0" class="pagination">
      <el-pagination
        v-model:current-page="page"
        v-model:page-size="pageSize"
        :page-sizes="[12, 24]"
        :total="total"
        layout="total, prev, pager, next"
        background
        @current-change="handlePage"
      />
    </div>
  </div>
</template>

<style scoped>
.page-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 28px;
  gap: 20px;
  flex-wrap: wrap;
}
.page-head h1 {
  margin: 0 0 6px;
  font-size: 28px;
  font-weight: 800;
}
.page-sub {
  margin: 0;
  color: var(--text-light);
}
.works-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  margin-bottom: 32px;
}
.work-wrap {
  display: flex;
  flex-direction: column;
}
.ops {
  margin-top: 10px;
  padding: 8px 4px 0;
  display: flex;
  gap: 12px;
  justify-content: flex-end;
  border-top: 1px dashed var(--border);
}
.pagination {
  display: flex;
  justify-content: center;
}
@media (max-width: 960px) {
  .works-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
@media (max-width: 560px) {
  .works-grid {
    grid-template-columns: 1fr;
  }
}
</style>
