<script setup lang="ts">
import { computed, onMounted, reactive, ref } from 'vue'
import { useUserStore } from '@/stores/user'
import { useRouter } from 'vue-router'
import * as uploadApi from '@/api/upload'
import { ElMessage } from 'element-plus'

const userStore = useUserStore()
const router = useRouter()
const user = computed(() => userStore.user)

const form = reactive({
  nickname: '',
  bio: '',
  avatar: '',
})
const submitting = ref(false)
const uploading = ref(false)
const fileRef = ref()

onMounted(() => {
  if (user.value) {
    form.nickname = user.value.nickname || ''
    form.bio = user.value.bio || ''
    form.avatar = user.value.avatar || ''
  }
})

async function beforeAvatar(rawFile: File) {
  const isImg = /image\/(png|jpe?g|gif|webp|bmp)/.test(rawFile.type)
  if (!isImg) {
    ElMessage.error('只能上传图片')
    return false
  }
  uploading.value = true
  try {
    const res = await uploadApi.uploadImage(rawFile)
    form.avatar = res.url
    ElMessage.success('头像上传成功')
  } finally {
    uploading.value = false
  }
  return false
}

function removeAvatar() {
  form.avatar = ''
}

async function save() {
  submitting.value = true
  try {
    await userStore.updateProfile({
      nickname: form.nickname.trim() || undefined,
      bio: form.bio.trim() || undefined,
      avatar: form.avatar || undefined,
    })
    ElMessage.success('资料已更新')
  } finally {
    submitting.value = false
  }
}
</script>

<template>
  <div class="container page">
    <div class="grid">
      <aside class="side">
        <div class="avatar-card card">
          <div class="avatar-zone">
            <el-avatar :size="108" :src="form.avatar">
              {{ user?.nickname?.[0] || user?.username?.[0] || 'U' }}
            </el-avatar>
            <h3>{{ user?.nickname || user?.username }}</h3>
            <p class="username-sub">@{{ user?.username }}</p>
          </div>
          <ul class="stats">
            <li>
              <strong>{{ user?.email }}</strong>
              <span>邮箱</span>
            </li>
            <li>
              <strong>{{ user?.created_at ? new Date(user.created_at).toLocaleDateString('zh-CN') : '-' }}</strong>
              <span>加入时间</span>
            </li>
          </ul>
          <div class="side-actions">
            <el-button @click="router.push('/my-works')">我的作品</el-button>
            <el-button class="btn-primary" @click="router.push('/upload')">发布作品</el-button>
          </div>
        </div>
      </aside>

      <div class="main card">
        <div class="form">
          <h2 class="form-title">编辑个人资料</h2>
          <p class="form-sub">完善你的创客名片，让更多人认识你</p>

          <el-form label-position="top" @submit.prevent="save">
            <el-form-item label="头像">
              <div v-if="form.avatar" class="avatar-row">
                <el-image :src="form.avatar" class="avatar-preview" fit="cover" />
                <el-button type="danger" plain size="small" @click="removeAvatar">移除头像</el-button>
              </div>
              <el-upload
                v-else
                ref="fileRef"
                :auto-upload="false"
                :show-file-list="false"
                :before-upload="beforeAvatar"
                accept="image/*"
                class="avatar-upload"
              >
                <div class="avatar-placeholder">
                  <el-icon :size="28" color="#9ca3af"><Plus /></el-icon>
                  <span>点击上传头像</span>
                </div>
              </el-upload>
              <p class="tip">支持 PNG / JPG / GIF / WebP，单张不超过 10MB</p>
            </el-form-item>

            <el-form-item label="昵称">
              <el-input
                v-model="form.nickname"
                placeholder="显示给其他用户看的昵称"
                maxlength="50"
                show-word-limit
              />
            </el-form-item>

            <el-form-item label="个人简介">
              <el-input
                v-model="form.bio"
                type="textarea"
                :rows="5"
                placeholder="介绍一下你自己、你的擅长方向、联系方式等"
                maxlength="500"
                show-word-limit
              />
            </el-form-item>

            <div class="actions">
              <el-button size="large" @click="router.back()">取消</el-button>
              <el-button
                size="large"
                class="btn-primary"
                :loading="submitting"
                @click="save"
              >
                保存
              </el-button>
            </div>
          </el-form>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.grid {
  display: grid;
  grid-template-columns: 300px 1fr;
  gap: 24px;
  align-items: flex-start;
}
.side {
  position: sticky;
  top: 88px;
}
.avatar-card {
  padding: 28px 24px;
}
.avatar-zone {
  text-align: center;
  padding-bottom: 20px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 20px;
}
.avatar-zone h3 {
  margin: 12px 0 2px;
  font-size: 18px;
  font-weight: 700;
}
.username-sub {
  color: var(--text-light);
  margin: 0;
  font-size: 13px;
}
.stats {
  list-style: none;
  padding: 0;
  margin: 0 0 20px;
}
.stats li {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 0;
  font-size: 13px;
}
.stats li strong {
  max-width: 60%;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  font-weight: 600;
  color: var(--text);
}
.stats li span {
  color: var(--text-light);
}
.side-actions {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.main {
  padding: 36px 40px;
}
.form-title {
  margin: 0 0 6px;
  font-size: 24px;
  font-weight: 800;
}
.form-sub {
  margin: 0 0 28px;
  color: var(--text-light);
}
.avatar-row {
  display: flex;
  align-items: center;
  gap: 16px;
}
.avatar-preview {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  border: 3px solid var(--border);
  overflow: hidden;
}
.avatar-upload .avatar-placeholder {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  border: 2px dashed var(--border);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: var(--text-light);
  font-size: 12px;
  gap: 4px;
  cursor: pointer;
  transition: all 0.2s;
}
.avatar-placeholder:hover {
  border-color: var(--primary);
  color: var(--primary);
}
.tip {
  margin: 6px 0 0;
  font-size: 12px;
  color: var(--text-light);
}
.actions {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
  margin-top: 12px;
  padding-top: 20px;
  border-top: 1px solid var(--border);
}

@media (max-width: 900px) {
  .grid {
    grid-template-columns: 1fr;
  }
  .side {
    position: static;
  }
  .main {
    padding: 20px;
  }
}
</style>
