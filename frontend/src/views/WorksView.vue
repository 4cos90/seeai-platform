<script setup lang="ts">
import { onMounted, ref, watch } from 'vue'
import * as worksApi from '@/api/works'
import type { Work } from '@/api/works'
import WorkCard from '@/components/WorkCard.vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const keyword = ref<string>('')
const works = ref<Work[]>([])
const total = ref(0)
const loading = ref(false)
const page = ref(1)
const pageSize = ref(12)

async function load() {
  loading.value = true
  try {
    const res = await worksApi.listWorks({
      page: page.value,
      page_size: pageSize.value,
      keyword: keyword.value || undefined,
    })
    works.value = res.items
    total.value = res.total
  } finally {
    loading.value = false
  }
}

function handleSearch() {
  page.value = 1
  load()
}

function handlePageChange(p: number) {
  page.value = p
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

onMounted(() => {
  if (route.query.q) {
    keyword.value = String(route.query.q)
  }
  load()
})

watch(() => route.query, (q) => {
  if (q.q !== undefined) {
    keyword.value = String(q.q)
    page.value = 1
    load()
  }
})
</script>

<template>
  <div class="container page">
    <div class="page-head">
      <div>
        <h1>作品广场</h1>
        <p class="page-sub">展示创客生态、作品产品、社区进展成果</p>
      </div>
      <div class="search-box">
        <el-input
          v-model="keyword"
          placeholder="搜索作品名称 / 介绍关键词"
          clearable
          prefix-icon="Search"
          size="large"
          @keyup.enter="handleSearch"
          @clear="handleSearch"
          style="width: 360px; max-width: 100%;"
        >
          <template #append>
            <el-button @click="handleSearch">搜索</el-button>
          </template>
        </el-input>
      </div>
    </div>

    <el-skeleton v-if="loading && works.length === 0" :rows="6" animated />

    <div v-else class="works-grid">
      <WorkCard v-for="item in works" :key="item.id" :work="item" />
      <el-empty
        v-if="works.length === 0"
        description="没有找到相关作品，换个关键词试试吧~"
      />
    </div>

    <div v-if="total > 0" class="pagination">
      <el-pagination
        v-model:current-page="page"
        v-model:page-size="pageSize"
        :page-sizes="[12, 24, 48]"
        :total="total"
        layout="total, sizes, prev, pager, next, jumper"
        background
        @size-change="handlePageChange"
        @current-change="handlePageChange"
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
