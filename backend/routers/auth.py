from fastapi import FastAPI, HTTPException, Depends, APIRouter
from starlette import status
from typing import List, Optional
import models as models
import schemas as schemas
import database as database
from database import engine, SessionLocal
from sqlalchemy.orm import Session
import uuid
from uuid import UUID
import oauth2 as oauth2


router = APIRouter(
    prefix="/auth",
    tags=['Auth']
)


@router.post('/register', status_code=status.HTTP_200_OK, response_model=schemas.ProfileDisplay)
async def register_user(profile_info:schemas.ProfileCreate, db:Session = Depends(database.get_database))-> schemas.ProfileDisplay:
    new_profile_data = profile_info.model_dump(exclude_unset=True)

    new_email = new_profile_data['email'].strip().lower()
    new_name = new_profile_data['name_surname']

    if db.query(models.Profile).filter(models.Profile.email == new_email).first():
        raise HTTPException(detail="E-mail already registered!", status_code=status.HTTP_409_CONFLICT)


    new_profile:models.Profile = models.Profile(
        name_surname = new_name,
        email = new_email,
        password = new_profile_data['password'],
        department = new_profile_data['department'],
        semester = new_profile_data['semester']
    )
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return new_profile