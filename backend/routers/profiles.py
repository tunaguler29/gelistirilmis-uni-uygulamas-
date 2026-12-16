from fastapi import FastAPI, HTTPException, status, Depends, APIRouter
from starlette import status
from typing import List, Optional
import models as models
from schemas import profile
import database as database
from database import engine, SessionLocal
from sqlalchemy.orm import Session
import uuid
from uuid import UUID
import oauth2 as oauth2



router = APIRouter(
    prefix="/profiles",
    tags=['Profile']
)

@router.get('/me', status_code=status.HTTP_200_OK, response_model=profile.Profiles)
async def get_your_profile(db:Session = Depends(database.get_database), current_user:models.Profile = Depends(oauth2.get_current_user)) -> profile.Profiles:
    target_profile = db.query(models.Profile).filter(models.Profile.id == current_user.id).first()

    if not target_profile:
        raise HTTPException(detail="User not found!", status_code=status.HTTP_404_NOT_FOUND)

    return target_profile


@router.delete('/delete-me', status_code=status.HTTP_200_OK, response_model=str)
async def delete_your_profile(db:Session = Depends(database.get_database), current_user:models.Profile = Depends(oauth2.get_current_user)) -> str:
    target_profile = db.query(models.Profile).filter(models.Profile.id == current_user.id).first()

    if not target_profile:
        raise HTTPException(detail="User not found!", status_code=status.HTTP_404_NOT_FOUND)

    db.delete(target_profile)
    db.commit()
    

    return "Silindi"

