# SeeAI 创客社区平台

SeeAI 创客的「个人名片 + 产品集市」社区平台第一期实现。基于 **Vue 3 + FastAPI + PostgreSQL + Nginx + Docker**，当前迭代聚焦于「社区成果的维护与展示」。

## 功能一览（迭代 1）

- **公开访问（无需登录）**
  - 首页：品牌展示 + 最新作品
  - 作品广场：全部作品列表 + 关键词搜索 + 分页
  - 作品详情：作品介绍、封面/截图、B站嵌入视频、作者信息
- **用户系统（JWT 鉴权）**
  - 用户注册 / 用户登录
  - 个人中心：头像、昵称、简介维护
- **作品管理（需登录）**
  - 发布作品：名称、介绍、封面、多张截图、B站 iframe 嵌入代码
  - 编辑作品 / 删除作品（仅本人）
  - 我的作品列表
- **权限**
  - 上传图片接口需要鉴权
  - 发布 / 修改 / 删除作品接口需要鉴权，且仅作者可操作自己的作品

> 下一期规划：独立开发者 & AI 产品团购购买渠道，平台抽 10% / 90% 分润。

## 技术栈

| 层 | 选型 |
|----|------|
| 前端 | Vue 3 + TypeScript + Vite + Vue Router 4 + Pinia + Axios + Element Plus |
| 前端接入层 | Nginx（静态文件 + `/api` 反向代理）|
| 后端 | Python 3.12 + FastAPI + Uvicorn + SQLAlchemy 2.x + Pydantic v2 |
| 认证 | JWT (python-jose) + passlib(bcrypt) |
| 数据库 | PostgreSQL 16 |
| 部署 | Docker Compose |

## 快速开始

### 方式一：Docker Compose 一键部署（推荐）

前置要求：安装 Docker 与 Docker Compose。

```bash
cd seeai-platform

# 1. 复制环境变量
cp .env.example .env
# 编辑 .env，务必修改 JWT_SECRET_KEY 为随机强密钥（生产环境）

# 2. 构建并启动
docker compose up -d --build

# 3. 访问
# 前端：http://localhost:8080   (端口看 .env 的 WEB_PORT)
# 后端 API 文档：http://localhost:8080/api/docs  (通过前端 Nginx 代理)
```

常用命令：

```bash
# 查看日志
docker compose logs -f backend
docker compose logs -f frontend

# 停止但保留数据
docker compose down

# 停止并清理数据卷（慎用！会清空 Postgres 和上传文件）
docker compose down -v
```

### 方式二：本地开发（前后端分开跑）

#### 后端

```bash
cd backend
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

pip install -r requirements.txt

# 需要本地 PostgreSQL，或者修改 DATABASE_URL 为你的连接串
set DATABASE_URL=postgresql+psycopg2://user:pass@localhost:5432/seeai_platform
uvicorn app.main:app --reload --port 8000
# 文档：http://localhost:8000/docs
```

#### 前端

```bash
cd frontend
npm install
# 可选复制 env
cp .env.example .env
# 开发模式（Vite 已代理 /api 和 /uploads 到后端 8000）
npm run dev
# 访问 http://localhost:5173
```

## 目录结构

```
seeai-platform/
├── frontend/                # Vue 3 前端
│   ├── src/
│   │   ├── api/             # Axios 接口封装（auth / works / upload）
│   │   ├── components/      # 通用组件（WorkCard 等）
│   │   ├── router/          # Vue Router 路由 + 权限守卫
│   │   ├── stores/          # Pinia 状态（user）
│   │   ├── styles/          # 全局样式
│   │   ├── views/           # 页面：Home / Works / WorkDetail / UploadWork /
│   │   │                    #        MyWorks / Login / Register / Profile / 404
│   │   ├── App.vue          # 主布局（顶部导航 + 内容区 + 页脚）
│   │   └── main.ts
│   ├── Dockerfile           # 多阶段构建：node build → nginx serve
│   └── nginx.conf           # 前端容器内的 Nginx 站点配置
├── backend/                 # FastAPI 后端
│   ├── app/
│   │   ├── core/            # config / database / security(JWT&密码)
│   │   ├── models/          # SQLAlchemy 模型：User / Work
│   │   ├── routers/         # 路由：auth / works / upload
│   │   ├── schemas/         # Pydantic DTO
│   │   └── main.py          # FastAPI 入口 + lifespan 建表
│   ├── uploads/             # 用户上传目录（Docker volume 挂载）
│   ├── requirements.txt
│   └── Dockerfile
├── nginx/                   # 预留的全局 Nginx 配置参考（实际前端容器自带）
│   ├── nginx.conf
│   └── mime.types
├── docker-compose.yml       # 前端 + 后端 + PostgreSQL
├── .env.example
└── .gitignore
```

## API 速览

| 方法 | 路径 | 鉴权 | 说明 |
|------|------|------|------|
| POST | `/api/auth/register` | 否 | 用户注册 |
| POST | `/api/auth/login` | 否 | 用户登录（OAuth2 表单）返回 JWT |
| GET  | `/api/auth/me` | 是 | 当前登录用户信息 |
| PUT  | `/api/auth/me` | 是 | 更新个人资料 |
| GET  | `/api/works` | 否 | 作品列表（分页 + 关键词 + author_id 过滤）|
| GET  | `/api/works/{id}` | 否 | 作品详情 |
| POST | `/api/works` | 是 | 创建作品 |
| PUT  | `/api/works/{id}` | 是（仅作者）| 更新作品 |
| DELETE | `/api/works/{id}` | 是（仅作者）| 删除作品 |
| POST | `/api/upload/image` | 是 | 上传单张图片 |
| POST | `/api/upload/images` | 是 | 上传多张图片 |
| GET  | `/api/health` | 否 | 健康检查 |
| GET  | `/docs` / `/redoc` | 否 | FastAPI 自动文档（走 nginx 代理就是 `/api/docs`） |

## 认证方式

登录成功后响应：

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": { "id": 1, "username": "...", ... }
}
```

之后访问需要鉴权的接口，需在请求头携带：

```
Authorization: Bearer <access_token>
```

前端已通过 Axios 拦截器自动从 Pinia / localStorage 读取并注入。

## B 站嵌入说明

- 打开任意 B 站视频页 → 点「分享」→ 选「嵌入代码」→ 复制整段 `<iframe ...>...</iframe>`
- 在发布 / 编辑作品页粘贴到「B 站视频嵌入代码」输入框
- 详情页会自动提取 iframe，加上 sandbox 限制后安全渲染（支持全屏播放）

## 生产部署建议

1. 修改 `.env` 中的：
   - `JWT_SECRET_KEY`：`openssl rand -hex 32` 生成
   - `POSTGRES_PASSWORD`：强密码
2. 前端容器自带 Nginx，但如果需要 HTTPS / 域名，推荐在宿主机再套一层 Nginx + Let's Encrypt 反代到 `WEB_PORT`
3. 定期备份 Postgres 数据卷与 `backend_uploads` 卷
4. 关注后端的 `UPLOAD_DIR` 容量，必要时扩容或迁移到对象存储

## 后续规划（Phase 2）

- 产品团购渠道：独立开发者 / AI 产品上架
- 订单 & 支付（微信支付）：平台 10% / 创作者 90% 分润
- 创客名片体系、问答互动、评论点赞、活动入口
- 管理后台：作品审核、用户管理、订单管理
