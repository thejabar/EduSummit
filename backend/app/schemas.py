from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


# ---- User schemas ----
class UserBase(BaseModel):
    email: EmailStr
    username: str


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    password: Optional[str] = None
    is_active: Optional[bool] = None
    is_admin: Optional[bool] = None


class UserOut(UserBase):
    id: int
    is_active: bool
    is_admin: bool
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None


# ---- Category schemas ----
class CategoryBase(BaseModel):
    name: str
    slug: str
    description: Optional[str] = None


class CategoryCreate(CategoryBase):
    pass


class CategoryOut(CategoryBase):
    id: int
    tool_count: int
    created_at: datetime

    class Config:
        from_attributes = True


# ---- Tool schemas ----
class ToolBase(BaseModel):
    name: str
    repo_url: str
    description: Optional[str] = None
    category_id: Optional[int] = None
    license: Optional[str] = None
    mcp_enabled: bool = False
    skill_packs: Optional[str] = None
    install_guide: Optional[str] = None
    status: str = "Active"


class ToolCreate(ToolBase):
    pass


class ToolUpdate(BaseModel):
    name: Optional[str] = None
    repo_url: Optional[str] = None
    description: Optional[str] = None
    category_id: Optional[int] = None
    license: Optional[str] = None
    stars: Optional[int] = None
    forks: Optional[int] = None
    mcp_enabled: Optional[bool] = None
    skill_packs: Optional[str] = None
    install_guide: Optional[str] = None
    status: Optional[str] = None


class ToolOut(ToolBase):
    id: int
    stars: int
    forks: int
    last_commit_at: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# ---- Skill schemas ----
class SkillBase(BaseModel):
    name: str
    description: Optional[str] = None
    format: str = "json"
    download_url: Optional[str] = None
    compatible_with: Optional[str] = None
    tags: Optional[str] = None
    rating: int = 0


class SkillCreate(SkillBase):
    pass


class SkillOut(SkillBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# ---- MCP Server schemas ----
class MCPServerBase(BaseModel):
    name: str
    endpoint_url: Optional[str] = None
    transport: str = "stdio"
    status: str = "Unverified"


class MCPServerCreate(MCPServerBase):
    pass


class MCPServerOut(MCPServerBase):
    id: int
    last_checked_at: Optional[datetime] = None
    created_at: datetime

    class Config:
        from_attributes = True


# ---- Collection schemas ----
class CollectionBase(BaseModel):
    name: str
    description: Optional[str] = None
    is_public: bool = False


class CollectionCreate(CollectionBase):
    pass


class CollectionOut(CollectionBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True


# ---- Rating schemas ----
class RatingBase(BaseModel):
    score: int
    review_text: Optional[str] = None


class RatingCreate(RatingBase):
    pass


class RatingOut(RatingBase):
    id: int
    tool_id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True


# ---- Health ----
class HealthOut(BaseModel):
    status: str
    service: str
    version: str
