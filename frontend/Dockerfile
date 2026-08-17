# ---------- 构建阶段 ----------
FROM node:20-alpine AS builder

WORKDIR /app

# 先装依赖，利用缓存
COPY package.json ./
RUN npm config set registry https://registry.npmmirror.com \
    && npm install

# 构建
COPY . .
RUN npm run build

# ---------- 运行阶段（配合外部 Nginx 使用，dist 单独复制到 nginx 容器）----------
FROM nginx:1.27-alpine AS runner

COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
