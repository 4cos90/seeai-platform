<script setup lang="ts">
import { onMounted, ref } from 'vue'
import * as worksApi from '@/api/works'
import type { Work } from '@/api/works'
import WorkCard from '@/components/WorkCard.vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const recentWorks = ref<Work[]>([])
const loading = ref(true)

async function loadRecent() {
  try {
    const res = await worksApi.listWorks({ page: 1, page_size: 6 })
    recentWorks.value = res.items
  } finally {
    loading.value = false
  }
}

onMounted(loadRecent)
</script>

<template>
  <!-- Hero -->
  <section class="hero">
    <div class="hero-bg"></div>
    <div class="container hero-inner">
      <div class="hero-text">
        <span class="tag">创客 · 独立开发者 · AI 产品</span>
        <h1 class="hero-title">
          让创意被看见，<br />
          让热爱 <em>有回响</em>
        </h1>
        <p class="hero-desc">
          SeeAI 创客社区 — 汇聚国内最具活力的创客生态，
          展示每一份作品成果，探索独立开发者与 AI 产品的团购新玩法。
        </p>
        <div class="hero-actions">
          <el-button size="large" class="btn-primary" @click="router.push('/works')">
            逛作品广场
            <el-icon class="el-icon--right"><ArrowRight /></el-icon>
          </el-button>
          <el-button size="large" @click="router.push('/upload')">
            <el-icon><Upload /></el-icon>
            发布我的作品
          </el-button>
        </div>
        <div class="hero-stats">
          <div class="stat">
            <strong>3,280+</strong>
            <span>创客入驻</span>
          </div>
          <div class="stat">
            <strong>11,500+</strong>
            <span>作品发布</span>
          </div>
          <div class="stat">
            <strong>¥890K+</strong>
            <span>分成收入</span>
          </div>
        </div>
      </div>
      <div class="hero-art">
        <div class="card-float card-1">
          <div class="card-head"></div>
          <div class="card-body"></div>
        </div>
        <div class="card-float card-2">
          <div class="card-head"></div>
          <div class="card-body"></div>
        </div>
        <div class="card-float card-3">
          <div class="card-head"></div>
          <div class="card-body"></div>
        </div>
      </div>
    </div>
  </section>

  <!-- 价值主张 -->
  <section class="values container page">
    <div class="section-head">
      <h2>为什么选择 SeeAI</h2>
      <p>面向创客生态的一站式社区 + 变现平台</p>
    </div>
    <div class="value-grid">
      <div class="value-card">
        <div class="value-icon" style="background: linear-gradient(135deg, #6366f1, #8b5cf6);">
          <el-icon :size="28"><Promotion /></el-icon>
        </div>
        <h3>作品成果展示</h3>
        <p>作品介绍、截图、B站视频全方位呈现；公开访问、SEO 友好，让你的作品被更多人看到。</p>
      </div>
      <div class="value-card">
        <div class="value-icon" style="background: linear-gradient(135deg, #22d3ee, #06b6d4);">
          <el-icon :size="28"><Wallet /></el-icon>
        </div>
        <h3>团购分成模式</h3>
        <p>独立开发者 & AI 产品可通过平台以团购价售出，平台只抽 10%，90% 归创作者所有。</p>
      </div>
      <div class="value-card">
        <div class="value-icon" style="background: linear-gradient(135deg, #10b981, #14b8a6);">
          <el-icon :size="28"><Connection /></el-icon>
        </div>
        <h3>活跃创客生态</h3>
        <p>问答互动、作品互评、活动入口，构建属于创客自己的身份名片与社交网络。</p>
      </div>
    </div>
  </section>

  <!-- 最新作品 -->
  <section class="recent container page">
    <div class="section-head">
      <div>
        <h2>最新作品</h2>
        <p>看一看创客们最近都做了些什么</p>
      </div>
      <el-button type="primary" link @click="router.push('/works')">
        查看全部
        <el-icon class="el-icon--right"><ArrowRight /></el-icon>
      </el-button>
    </div>

    <el-skeleton v-if="loading" :rows="6" animated />
    <div v-else class="works-grid">
      <WorkCard v-for="item in recentWorks" :key="item.id" :work="item" />
      <el-empty
        v-if="recentWorks.length === 0"
        description="还没有作品，快来发布第一个吧！"
      />
    </div>
  </section>

  <!-- 行动号召 -->
  <section class="cta container page">
    <div class="cta-box">
      <div>
        <h2>准备好分享你的作品了吗？</h2>
        <p>加入 SeeAI 创客社区，让更多人为你的创意买单。</p>
      </div>
      <el-button size="large" class="btn-primary" @click="router.push('/register')">
        立即加入 →
      </el-button>
    </div>
  </section>
</template>

<style scoped>
.hero {
  position: relative;
  padding: 60px 0 80px;
  overflow: hidden;
}
.hero-bg {
  position: absolute;
  inset: -20% -10% auto auto;
  width: 700px;
  height: 700px;
  background: radial-gradient(circle at 30% 30%, rgba(99, 102, 241, 0.25), transparent 60%),
    radial-gradient(circle at 70% 70%, rgba(34, 211, 238, 0.25), transparent 60%);
  filter: blur(20px);
  z-index: 0;
}
.hero-inner {
  display: grid;
  grid-template-columns: 1.1fr 0.9fr;
  gap: 40px;
  align-items: center;
  position: relative;
  z-index: 1;
}
.hero-title {
  font-size: 48px;
  font-weight: 800;
  line-height: 1.2;
  margin: 16px 0 20px;
  color: var(--text);
}
.hero-title em {
  font-style: normal;
  background: linear-gradient(135deg, var(--primary), var(--accent));
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}
.hero-desc {
  font-size: 16px;
  color: var(--text-light);
  line-height: 1.8;
  margin: 0 0 32px;
  max-width: 520px;
}
.hero-actions {
  display: flex;
  gap: 12px;
  margin-bottom: 40px;
  flex-wrap: wrap;
}
.hero-stats {
  display: flex;
  gap: 40px;
  flex-wrap: wrap;
}
.stat strong {
  display: block;
  font-size: 28px;
  font-weight: 800;
  color: var(--text);
  margin-bottom: 4px;
}
.stat span {
  color: var(--text-light);
  font-size: 13px;
}

.hero-art {
  position: relative;
  height: 440px;
}
.card-float {
  position: absolute;
  width: 260px;
  height: 320px;
  background: #fff;
  border-radius: 16px;
  box-shadow: 0 30px 60px -20px rgba(99, 102, 241, 0.3);
  overflow: hidden;
  border: 1px solid rgba(99, 102, 241, 0.1);
}
.card-1 {
  top: 20px;
  left: 40px;
  transform: rotate(-6deg);
  animation: float 6s ease-in-out infinite;
}
.card-2 {
  top: 60px;
  left: 160px;
  transform: rotate(4deg);
  animation: float 7s ease-in-out infinite 0.6s;
}
.card-3 {
  top: 100px;
  left: 280px;
  transform: rotate(-2deg);
  animation: float 8s ease-in-out infinite 1.2s;
}
.card-head {
  height: 160px;
  background: linear-gradient(135deg, var(--primary), var(--accent));
}
.card-2 .card-head {
  background: linear-gradient(135deg, #f472b6, #f59e0b);
}
.card-3 .card-head {
  background: linear-gradient(135deg, #10b981, #22d3ee);
}
.card-body {
  padding: 16px;
}
.card-body::before {
  content: '';
  display: block;
  width: 60%;
  height: 10px;
  border-radius: 4px;
  background: #f3f4f6;
  margin-bottom: 10px;
}
.card-body::after {
  content: '';
  display: block;
  width: 100%;
  height: 70px;
  border-radius: 6px;
  background: linear-gradient(180deg, #f3f4f6 0%, #e5e7eb 100%);
  margin-top: 16px;
}

@keyframes float {
  0%, 100% { transform: translateY(0) rotate(var(--r, 0deg)); }
  50% { transform: translateY(-16px) rotate(var(--r, 0deg)); }
}

.section-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 28px;
  flex-wrap: wrap;
  gap: 12px;
}
.section-head h2 {
  font-size: 28px;
  font-weight: 800;
  margin: 0 0 6px;
  color: var(--text);
}
.section-head p {
  margin: 0;
  color: var(--text-light);
  font-size: 14px;
}

.value-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}
.value-card {
  padding: 28px;
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 16px;
  transition: all 0.25s;
}
.value-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 16px 40px -16px rgba(0, 0, 0, 0.12);
}
.value-icon {
  width: 52px;
  height: 52px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  margin-bottom: 18px;
}
.value-card h3 {
  font-size: 18px;
  margin: 0 0 10px;
}
.value-card p {
  color: var(--text-light);
  line-height: 1.7;
  margin: 0;
  font-size: 14px;
}

.works-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}

.cta-box {
  background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
  border-radius: 20px;
  padding: 48px 56px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 24px;
  color: #fff;
  flex-wrap: wrap;
}
.cta-box h2 {
  margin: 0 0 8px;
  font-size: 26px;
}
.cta-box p {
  margin: 0;
  opacity: 0.85;
}
.cta-box .el-button {
  background: #fff !important;
  color: var(--primary) !important;
  border: none;
  font-weight: 700;
}

@media (max-width: 960px) {
  .hero-inner {
    grid-template-columns: 1fr;
  }
  .hero-art {
    display: none;
  }
  .value-grid, .works-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  .hero-title {
    font-size: 36px;
  }
  .cta-box {
    padding: 32px 24px;
  }
}
@media (max-width: 560px) {
  .value-grid, .works-grid {
    grid-template-columns: 1fr;
  }
  .hero-title {
    font-size: 28px;
  }
}
</style>
