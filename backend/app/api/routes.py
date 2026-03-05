from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import uuid

from app.api import schemas
from app.db.database import get_db
from app.db.models import User, UserInterest, LearningPreference
from app.services.personalization_engine import generate_explanation

router = APIRouter()

@router.post("/profile/", response_model=schemas.UserResponse)
async def create_profile(user: schemas.UserCreate, db: AsyncSession = Depends(get_db)):
    db_user = User(name=user.name, email=user.email, password_hash=user.password + "_hash")
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    
    # Add default preferences
    pref = LearningPreference(user_id=db_user.id)
    db.add(pref)
    await db.commit()
    
    return db_user

@router.post("/profile/interests")
async def update_interests(req: schemas.UpdateInterestsRequest, db: AsyncSession = Depends(get_db)):
    # Delete old interests
    # In production, use a more optimized delete statement
    result = await db.execute(select(UserInterest).where(UserInterest.user_id == req.user_id))
    for interest in result.scalars().all():
        await db.delete(interest)
        
    for interest_str in req.interests:
        db_interest = UserInterest(user_id=req.user_id, interest_type=interest_str)
        db.add(db_interest)
        
    await db.commit()
    return {"status": "updated interests"}

@router.post("/profile/preferences")
async def update_preferences(req: schemas.UpdatePreferencesRequest, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(LearningPreference).where(LearningPreference.user_id == req.user_id))
    pref = result.scalar_one_or_none()
    
    if pref:
        pref.learning_style = req.learning_style
        pref.goal = req.goal
    else:
        pref = LearningPreference(
            user_id=req.user_id,
            learning_style=req.learning_style, 
            goal=req.goal
        )
        db.add(pref)
        
    await db.commit()
    return {"status": "updated preferences"}

@router.post("/learning/explain", response_model=schemas.ExplanationResponse)
async def explain_concept(req: schemas.ExplainRequest, db: AsyncSession = Depends(get_db)):
    try:
        result = await generate_explanation(req.user_id, req.topic, db)
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
