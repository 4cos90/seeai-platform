from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field

from .user import UserResponse


class WorkBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str = Field(..., min_length=1)
    bilibili_embed: Optional[str] = None


class WorkCreate(WorkBase):
    screenshot_urls: Optional[List[str]] = None
    cover_image: Optional[str] = None


class WorkUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    screenshot_urls: Optional[List[str]] = None
    bilibili_embed: Optional[str] = None
    cover_image: Optional[str] = None


class WorkResponse(WorkBase):
    id: int
    cover_image: Optional[str] = None
    screenshot_urls: Optional[List[str]] = None
    author_id: int
    author: Optional[UserResponse] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class WorkListResponse(BaseModel):
    total: int
    items: List[WorkResponse]
