from typing import Optional

from pydantic import Field

from core.common.dtos import BaseDto, TimestampedDto


class CreatePostDto(BaseDto):
    title: str = Field(..., min_length=1, max_length=200)
    content: str = Field(..., min_length=1)


class UpdatePostDto(BaseDto):
    title: Optional[str] = Field(None, max_length=200)
    content: Optional[str] = None


class PostResponseDto(TimestampedDto):
    id: int
    title: str
    content: str
    user_id: int
