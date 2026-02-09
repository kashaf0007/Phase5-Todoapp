"""
Tag API Endpoints
"""

from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlmodel import Session, select

from ...database import get_session
from ...models import User
from ..dependencies import get_current_user
from ...models.tag import Tag


router = APIRouter()


class TagCreate(BaseModel):
    """Request model for creating a tag"""
    name: str
    color: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "name": "work",
                "color": "#FF0000"
            }
        }


class TagResponse(BaseModel):
    """Response model for tag"""
    id: int
    name: str
    color: Optional[str]
    user_id: str
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


@router.post("/{user_id}/tags", response_model=TagResponse, status_code=status.HTTP_201_CREATED)
async def create_tag(
    user_id: str,
    tag_data: TagCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Create a tag for a user.
    """
    # Create the tag
    tag = Tag(
        name=tag_data.name,
        color=tag_data.color,
        user_id=current_user.id
    )

    session.add(tag)
    session.commit()
    session.refresh(tag)

    return tag


@router.get("/{user_id}/tags", response_model=List[TagResponse])
async def get_tags(
    user_id: str,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Get all tags for a user.
    """
    statement = select(Tag).where(Tag.user_id == current_user.id)
    tags = session.exec(statement).all()
    return tags