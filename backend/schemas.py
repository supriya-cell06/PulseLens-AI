from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class UserRegister(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., min_length=5, max_length=150)
    password: str = Field(..., min_length=6, max_length=100)


class UserLogin(BaseModel):
    email: str = Field(..., min_length=5, max_length=150)
    password: str = Field(..., min_length=1, max_length=100)


class UserPublic(BaseModel):
    id: int
    full_name: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserPublic


class VitalScanCreate(BaseModel):
    subject_name: str = Field(default="Anonymous User", max_length=100)
    bpm: int = Field(..., ge=35, le=220)
    fft_bpm: Optional[int] = Field(default=None, ge=35, le=220)
    hrv_rmssd: int = Field(..., ge=1, le=250)
    stress_index: int = Field(..., ge=0, le=100)
    signal_quality: str = Field(default="High", max_length=40)
    lighting_status: str = Field(default="Optimal", max_length=50)
    notes: Optional[str] = Field(default=None, max_length=250)


class VitalScanResponse(VitalScanCreate):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True
