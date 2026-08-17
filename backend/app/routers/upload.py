import os
import uuid
from datetime import datetime
from typing import List

from fastapi import APIRouter, Depends, File, UploadFile, HTTPException, status
from fastapi.responses import FileResponse

from ..core.config import settings
from ..core.security import get_current_user
from ..models.user import User

router = APIRouter(prefix="/api/upload", tags=["上传"])

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp", "bmp"}


def ensure_upload_dir():
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)


def allowed_file(filename: str) -> bool:
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def get_file_ext(filename: str) -> str:
    return filename.rsplit(".", 1)[1].lower()


@router.post("/image")
async def upload_image(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
):
    """上传单张图片（需登录）"""
    ensure_upload_dir()

    if not file.filename or not allowed_file(file.filename):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"不支持的文件类型，仅允许: {', '.join(ALLOWED_EXTENSIONS)}",
        )

    contents = await file.read()
    if len(contents) > settings.MAX_UPLOAD_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"文件过大，最大 {settings.MAX_UPLOAD_SIZE // 1024 // 1024}MB",
        )

    ext = get_file_ext(file.filename)
    date_str = datetime.now().strftime("%Y%m%d")
    unique_name = f"{date_str}_{uuid.uuid4().hex}.{ext}"
    file_path = os.path.join(settings.UPLOAD_DIR, unique_name)

    with open(file_path, "wb") as f:
        f.write(contents)

    # 返回可访问的 URL 路径
    return {
        "url": f"/uploads/{unique_name}",
        "filename": unique_name,
        "size": len(contents),
    }


@router.post("/images")
async def upload_images(
    files: List[UploadFile] = File(...),
    current_user: User = Depends(get_current_user),
):
    """批量上传图片（需登录）"""
    ensure_upload_dir()
    results = []

    for file in files:
        if not file.filename or not allowed_file(file.filename):
            continue
        contents = await file.read()
        if len(contents) > settings.MAX_UPLOAD_SIZE:
            continue

        ext = get_file_ext(file.filename)
        date_str = datetime.now().strftime("%Y%m%d")
        unique_name = f"{date_str}_{uuid.uuid4().hex}.{ext}"
        file_path = os.path.join(settings.UPLOAD_DIR, unique_name)

        with open(file_path, "wb") as f:
            f.write(contents)

        results.append(
            {
                "url": f"/uploads/{unique_name}",
                "filename": unique_name,
                "size": len(contents),
            }
        )

    return {"count": len(results), "items": results}
