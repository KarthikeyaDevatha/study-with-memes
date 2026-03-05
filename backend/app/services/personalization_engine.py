import random
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
import uuid

from app.db.models import User, UserInterest, LearningPreference
from app.services.prompt_generator import prompt_generator

async def get_user_profile(user_id: uuid.UUID, db: AsyncSession):
    # Fetch user, interests, and preferences
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()
    if not user:
        return None
        
    interests_result = await db.execute(
        select(UserInterest).where(UserInterest.user_id == user_id)
    )
    interests = [i.interest_type for i in interests_result.scalars().all()]
    
    pref_result = await db.execute(
        select(LearningPreference).where(LearningPreference.user_id == user_id)
    )
    pref = pref_result.scalar_one_or_none()
    
    return {
        "interests": interests if interests else ["General"],
        "learning_style": pref.learning_style if pref else "Simple explanation",
        "goal": pref.goal if pref else "Understand concept deeply"
    }

def determine_strategy(profile: dict) -> dict:
    interests = profile["interests"]
    style = profile["learning_style"]
    goal = profile["goal"]
    
    # Select Primary Interest
    primary_interest = random.choice(interests) if interests else "General"
    
    strategy = {
        "analogy_domain": primary_interest,
        "format": "standard",
        "tone": "neutral",
        "depth": "medium"
    }

    # Style Rules
    if style == "Story mode":
        strategy["format"] = "narrative"
        strategy["tone"] = "engaging and chronological"
    elif style == "Meme learning":
        strategy["format"] = "humorous"
        strategy["tone"] = "internet culture, short, punchy"
    elif style == "Exam focused explanation":
        strategy["format"] = "structured"
        strategy["tone"] = "academic, precise"
    elif style == "Visual diagram explanation":
        strategy["format"] = "text-based-visual-descriptions"

    # Goal Rules
    if goal == "Pass exam":
        strategy["depth"] = "key definitions, formulas, memorization techniques"
    elif goal == "Interview preparation":
        strategy["depth"] = "real world examples, trade-offs, follow-up questions"
    elif goal == "Understand concept deeply":
        strategy["depth"] = "first principles, detailed mechanics"
    elif goal == "Quick revision":
        strategy["depth"] = "executive summary, high-level points only"

    return strategy

async def generate_explanation(user_id: uuid.UUID, topic: str, db: AsyncSession):
    profile = await get_user_profile(user_id, db)
    if not profile:
        raise ValueError("User not found")
        
    strategy = determine_strategy(profile)
    final_prompt = prompt_generator.generate_personalized_prompt(topic, strategy)
    
    # Mock LLM Call
    response_text = f"[MOCK LLM RESPONSE FOR {topic}]\n\n{final_prompt}"
    
    return {
        "explanation": response_text,
        "metadata": {
            "applied_interest": strategy["analogy_domain"],
            "applied_style": profile["learning_style"],
            "applied_goal": profile["goal"]
        }
    }
