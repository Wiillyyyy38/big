from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = 'bearer'


class TokenPayload(BaseModel):
    sub: int
    tenant_id: int
    role: str
    type: str


class CompanyCreate(BaseModel):
    name: str


class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role_id: int
    is_active: bool = True


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    role_id: Optional[int] = None
    is_active: Optional[bool] = None


class UserOut(UserBase):
    id: int
    tenant_id: int

    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    company_name: str
    email: EmailStr
    password: str


class RefreshRequest(BaseModel):
    refresh_token: str


class InventoryOut(BaseModel):
    id: int
    tenant_id: int
    product_id: int
    location_id: Optional[int]
    quantity: int
    min_stock_alert: bool


class InventoryUpdate(BaseModel):
    quantity: int


class DocumentOut(BaseModel):
    id: int
    filename: str
    parsed_text: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class PickingRequest(BaseModel):
    nodes: list[str]
    edges: list[tuple[str, str, float]]
    start: str


class PickingResponse(BaseModel):
    path: list[str]
    cost: float
