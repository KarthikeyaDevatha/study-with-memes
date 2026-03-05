from pydantic import BaseModel, EmailStr
from typing import List, Optional
import uuid

# User Schemas
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: uuid.UUID
    name: str
    email: EmailStr
    
    class Config:
        from_attributes = True

# Profile Schemas
class UpdateInterestsRequest(BaseModel):
    user_id: uuid.UUID
    interests: List[str]

class UpdatePreferencesRequest(BaseModel):
    user_id: uuid.UUID
    learning_style: str
    goal: str

# Explanation Schemas
class ExplainRequest(BaseModel):
    user_id: uuid.UUID
    topic: str

class ExplanationMetadata(BaseModel):
    applied_interest: str
    applied_style: str
    applied_goal: str

class ExplanationResponse(BaseModel):
    explanation: str
    metadata: ExplanationMetadata
