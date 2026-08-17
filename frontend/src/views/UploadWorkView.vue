<script setup lang="ts">
import { onMounted, reactive, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import * as worksApi from '@/api/works'
import * as uploadApi from '@/api/upload'
import { ElMessage, type UploadFile, type UploadProps } from 'element-plus'

const router = useRouter()
const route = useRoute()

const form = reactive({
  title: '',
  description: '',
  bilibili_embed: '',
  cover_image: '',
  screenshot_urls: [] as string[],
})

const submitting = ref(false)
const editing = ref<number | null>(null)
const pageTitle = ref('发布新作品')
const coverFileRef = ref()
const shotFileRef = ref()

// 封面上传
const coverUploading = ref(false)
const coverFileList = ref<UploadFile[]>([])
const onCoverChange: UploadProps['onChange'] = (uploadFile) => {
  coverFileList.value = uploadFile.raw ? [uploadFile] : []
}
const beforeCoverUpload: UploadProps['beforeUpload'] = async (rawFile) => {
  const isImg = /image\/(png|jpe?g|gif|webp|bmp)/.test(rawFile.type)
  if (!isImg) {
    ElMessage.error('封面只能上传图片文件')
    return false
  }
  if (rawFile.size > 10 * 1024 * 1024) {
    ElMessage.error('单张图片不能超过 10MB')
    return false
  }
  coverUploading.value = true
  try {
    const res = await uploadApi.uploadImage(rawFile as File)
    form.cover_image = res.url
    ElMessage.success('封面上传成功')
  } catch (e: any) {
    ElMessage.error('封面上传失败')
  } finally {
    coverUploading.value = false
    coverFileList.value = []
  }
  return false // 不使用默认上传
}
function removeCover() {
  form.cover_image = ''
  coverFileList.value = []
}

// 截图上传
const shotsUploading = ref(false)
const shotFileList = ref<UploadFile[]>([])
const onShotChange: UploadProps['onChange'] = (uploadFile, uploadFiles) => {
  shotFileList.value = uploadFiles
}
const beforeShotUpload: UploadProps['beforeUpload'] = async (rawFile) => {
  const isImg = /image\/(png|jpe?g|gif|webp|bmp)/.test(rawFile.type)
  if (!isImg) {
    ElMessage.warning(`跳过非图片文件：${rawFile.name}`)
    return false
  }
  shotsUploading.value = true
  try {
    const res = await uploadApi.uploadImage(rawFile as File)
    form.screenshot_urls.push(res.url)
  } catch {
    ElMessage.error(`上传失败：${rawFile.name}`)
  } finally {
    shotsUploading.value = false
  }
  return false
}
function removeShot(idx: number) {
  form.screenshot_urls.splice(idx, 1)
}

// B 站嵌入帮助
function showBiliHelp() {
  ElMessage({
    message: '打开 B 站视频 → 分享 → 嵌入代码 → 复制整段 iframe 粘贴到这里',
    type: 'info',
    duration: 5000,
  })
}

async function submit() {
  if (!form.title.trim()) return ElMessage.warning('请填写作品名称')
  if (!form.description.trim()) return ElMessage.warning('请填写作品介绍')
  submitting.value = true
  try {
    const payload = {
      title: form.title.trim(),
      description: form.description.trim(),
      cover_image: form.cover_image || undefined,
      screenshot_urls: form.screenshot_urls.length ? form.screenshot_urls : undefined,
      bilibili_embed: form.bilibili_embed.trim() || undefined,
    }
    if (editing.value) {
      await worksApi.updateWork(editing.value, payload)
      ElMessage.success('作品已更新')
    } else {
      const created = await worksApi.createWork(payload)
      ElMessage.success('发布成功')
      router.replace(`/works/${created.id}`)
      return
    }
    router.push('/my-works')
  } catch (e: any) {
    // 错误已由拦截器提示
  } finally {
    submitting.value = false
  }
}

async function loadEdit() {
  const editId = route.query.edit ? Number(route.query.edit) : 0
  if (!editId) return
  editing.value = editId
  pageTitle.value = '编辑作品'
  try {
    const w = await worksApi.getWork(editId)
    form.title = w.title
    form.description = w.description
    form.bilibili_embed = w.bilibili_embed || ''
    form.cover_image = w.cover_image || ''
    form.screenshot_urls = w.screenshot_urls || []
  } catch {
    ElMessage.error('加载作品失败')
  }
}

onMounted(loadEdit)
</script>

<template>
  <div class="container page">
    <div class="row">
      <div class="form-wrap">
        <h1 class="form-title">{{ pageTitle }}</h1>
        <p class="form-sub">让更多人看到你的作品，发布你的创意成果</p>

        <el-form label-position="top" @submit.prevent="submit">
          <el-form-item label="作品名称" required>
            <el-input
              v-model="form.title"
              placeholder="给作品起一个响亮的名字，最多 200 字"
              maxlength="200"
              show-word-limit
              size="large"
            />
          </el-form-item>

          <el-form-item label="作品介绍" required>
            <el-input
              v-model="form.description"
              type="textarea"
              :rows="8"
              placeholder="详细介绍作品的功能、特点、使用场景等，支持换行"
              maxlength="10000"
              show-word-limit
            />
          </el-form-item>

          <el-form-item label="作品封面">
            <div v-if="form.cover_image" class="cover-preview">
              <el-image :src="form.cover_image" fit="cover" class="cover-img" />
              <el-button type="danger" plain size="small" @click="removeCover">移除封面</el-button>
            </div>
            <el-upload
              v-else
              ref="coverFileRef"
              :auto-upload="false"
              :show-file-list="false"
              :on-change="onCoverChange"
              :before-upload="beforeCoverUpload"
              accept="image/*"
              drag
              class="cover-drag"
              @click="coverFileRef?.submit?.()"
            >
              <el-icon class="uploader-icon"><UploadFilled /></el-icon>
              <div class="upload-text">
                点击或拖拽上传封面图（推荐 16:9，最大 10MB）
              </div>
            </el-upload>
            <div v-if="coverFileList.length > 0" style="margin-top: 8px;">
              <el-button
                size="small"
                type="primary"
                :loading="coverUploading"
                @click="beforeCoverUpload(coverFileList[0].raw as File)"
              >
                开始上传
              </el-button>
            </div>
          </el-form-item>

          <el-form-item label="作品截图（可多张）">
            <div v-if="form.screenshot_urls.length" class="shots-preview">
              <div v-for="(url, i) in form.screenshot_urls" :key="i" class="shot-item">
                <el-image :src="url" fit="cover" class="shot-img" />
                <div class="shot-mask" @click="removeShot(i)">
                  <el-icon><Delete /></el-icon>
                </div>
              </div>
            </div>
            <el-upload
              ref="shotFileRef"
              multiple
              :auto-upload="false"
              :show-file-list="true"
              :file-list="shotFileList"
              :on-change="onShotChange"
              :before-upload="beforeShotUpload"
              accept="image/*"
              drag
              class="shots-drag"
            >
              <el-icon class="uploader-icon"><PictureFilled /></el-icon>
              <div class="upload-text">
                点击或拖拽上传多张截图（单张最大 10MB）
              </div>
            </el-upload>
            <div v-if="shotFileList.length > 0" style="margin-top: 8px;">
              <el-button
                size="small"
                type="primary"
                :loading="shotsUploading"
                @click="Promise.all(shotFileList.map(f => beforeShotUpload(f.raw as File))).then(() => { shotFileList = [] })"
              >
                上传全部（{{ shotFileList.length }}）
              </el-button>
            </div>
          </el-form-item>

          <el-form-item label="B 站视频嵌入代码">
            <el-input
              v-model="form.bilibili_embed"
              type="textarea"
              :rows="4"
              placeholder='粘贴 B 站视频分享中「嵌入代码」的整段 iframe，例：&lt;iframe src="//player.bilibili.com/player.html?aid=..."&gt;&lt;/iframe&gt;'
            />
            <el-button link type="primary" @click="showBiliHelp">
              <el-icon><QuestionFilled /></el-icon>
              不知道怎么获取？
            </el-button>
          </el-form-item>

          <div class="form-actions">
            <el-button size="large" @click="router.back()">取消</el-button>
            <el-button
              size="large"
              class="btn-primary"
              :loading="submitting"
              @click="submit"
            >
              {{ editing ? '保存修改' : '立即发布' }}
            </el-button>
          </div>
        </el-form>
      </div>
    </div>
  </div>
</template>

<style scoped>
.row {
  max-width: 820px;
  margin: 0 auto;
}
.form-wrap {
  background: #fff;
  padding: 36px 40px;
  border-radius: 16px;
  border: 1px solid var(--border);
}
.form-title {
  font-size: 26px;
  font-weight: 800;
  margin: 0 0 6px;
}
.form-sub {
  color: var(--text-light);
  margin: 0 0 28px;
}
.cover-drag, .shots-drag {
  width: 100%;
}
.uploader-icon {
  font-size: 40px;
  color: var(--primary);
  margin-bottom: 8px;
}
.upload-text {
  color: var(--text-light);
  font-size: 13px;
}
.cover-preview {
  display: flex;
  align-items: center;
  gap: 16px;
}
.cover-img {
  width: 260px;
  height: 146px;
  border-radius: 10px;
  overflow: hidden;
  border: 1px solid var(--border);
}
.shots-preview {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 10px;
  margin-bottom: 10px;
}
.shot-item {
  position: relative;
  aspect-ratio: 4 / 3;
  border-radius: 8px;
  overflow: hidden;
  border: 1px solid var(--border);
}
.shot-img {
  width: 100%;
  height: 100%;
}
.shot-mask {
  position: absolute;
  inset: 0;
  background: rgba(239, 68, 68, 0.75);
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.2s;
  cursor: pointer;
}
.shot-item:hover .shot-mask {
  opacity: 1;
}
.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 12px;
  padding-top: 20px;
  border-top: 1px solid var(--border);
}

@media (max-width: 768px) {
  .form-wrap {
    padding: 20px;
  }
  .shots-preview {
    grid-template-columns: repeat(3, 1fr);
  }
  .cover-img {
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 9;
  }
}
</style>
