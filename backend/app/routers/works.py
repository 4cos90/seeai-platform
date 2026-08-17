import json
import os
from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..core.security import get_current_user, get_current_user_optional
from ..models.user import User
from ..models.work import Work
from ..schemas.work import WorkCreate, WorkUpdate, WorkResponse, WorkListResponse

router = APIRouter(prefix="/api/works", tags=["作品"])


def parse_screenshots(urls_str: Optional[str]) -> Optional[List[str]]:
    if not urls_str:
        return None
    try:
        return json.loads(urls_str)
    except (json.JSONDecodeError, TypeError):
        return None


def serialize_screenshots(urls: Optional[List[str]]) -> Optional[str]:
    if urls is None:
        return None
    return json.dumps(urls, ensure_ascii=False)


def work_to_response(work: Work) -> WorkResponse:
    return WorkResponse(
        id=work.id,
        title=work.title,
        description=work.description,
        cover_image=work.cover_image,
        screenshot_urls=parse_screenshots(work.screenshot_urls),
        bilibili_embed=work.bilibili_embed,
        author_id=work.author_id,
        author=work.author,
        created_at=work.created_at,
        updated_at=work.updated_at,
    )


@router.get("", response_model=WorkListResponse)
def list_works(
    page: int = Query(1, ge=1),
    page_size: int = Query(12, ge=1, le=100),
    keyword: Optional[str] = None,
    author_id: Optional[int] = None,
    db: Session = Depends(get_db),
    _: Optional[User] = Depends(get_current_user_optional),
):
    """作品列表（公开，无需登录）"""
    query = db.query(Work)

    if keyword:
        like = f"%{keyword}%"
        query = query.filter(
            (Work.title.like(like)) | (Work.description.like(like))
        )
    if author_id:
        query = query.filter(Work.author_id == author_id)

    total = query.count()
    works = (
        query.order_by(Work.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
        .all()
    )

    return WorkListResponse(
        total=total,
        items=[work_to_response(w) for w in works],
    )


@router.get("/{work_id}", response_model=WorkResponse)
def get_work(
    work_id: int,
    db: Session = Depends(get_db),
    _: Optional[User] = Depends(get_current_user_optional),
):
    """作品详情（公开）"""
    work = db.query(Work).filter(Work.id == work_id).first()
    if not work:
        raise HTTPException(status_code=404, detail="作品不存在")
    return work_to_response(work)


@router.post("", response_model=WorkResponse, status_code=status.HTTP_201_CREATED)
def create_work(
    work_in: WorkCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """创建作品（需登录）"""
    work = Work(
        title=work_in.title,
        description=work_in.description,
        cover_image=work_in.cover_image,
        screenshot_urls=serialize_screenshots(work_in.screenshot_urls),
        bilibili_embed=work_in.bilibili_embed,
        author_id=current_user.id,
    )
    db.add(work)
    db.commit()
    db.refresh(work)
    return work_to_response(work)


@router.put("/{work_id}", response_model=WorkResponse)
def update_work(
    work_id: int,
    work_in: WorkUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """更新作品（仅作者）"""
    work = db.query(Work).filter(Work.id == work_id).first()
    if not work:
        raise HTTPException(status_code=404, detail="作品不存在")
    if work.author_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权修改此作品",
        )

    update_data = work_in.model_dump(exclude_unset=True)
    if "screenshot_urls" in update_data:
        update_data["screenshot_urls"] = serialize_screenshots(
            update_data["screenshot_urls"]
        )

    for field, value in update_data.items():
        setattr(work, field, value)

    db.commit()
    db.refresh(work)
    return work_to_response(work)


@router.delete("/{work_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_work(
    work_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """删除作品（仅作者）"""
    work = db.query(Work).filter(Work.id == work_id).first()
    if not work:
        raise HTTPException(status_code=404, detail="作品不存在")
    if work.author_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="无权删除此作品",
        )
    db.delete(work)
    db.commit()
