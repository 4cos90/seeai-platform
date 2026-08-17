import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from .core.config import settings
from .core.database import engine, Base
from .routers import auth, works, upload


def init_db():
    """初始化数据库表"""
    # 确保 uploads 目录存在
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    # 创建所有表
    Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时
    init_db()
    yield
    # 关闭时（暂不需要清理）


app = FastAPI(
    title=settings.APP_NAME,
    description="SeeAI 创客社区平台 API",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 静态文件 - 上传目录
app.mount(
    "/uploads",
    StaticFiles(directory=settings.UPLOAD_DIR),
    name="uploads",
)

# 路由
app.include_router(auth.router)
app.include_router(works.router)
app.include_router(upload.router)


@app.get("/api/health")
def health_check():
    """健康检查"""
    return {"status": "ok", "app": settings.APP_NAME}


@app.get("/")
def root():
    return {
        "name": settings.APP_NAME,
        "docs": "/docs",
        "health": "/api/health",
    }
