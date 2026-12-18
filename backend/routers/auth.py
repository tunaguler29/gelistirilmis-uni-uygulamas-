from fastapi import FastAPI, HTTPException, Depends, APIRouter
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
from hashing import Hash



router = APIRouter(
    prefix="/auth",
    tags=['Auth']
)

#ege üniversitesi mail olmasına bakılma eklencek
@router.post('/register', status_code=status.HTTP_200_OK, response_model=str)
async def register_user(profile_info:profile.ProfileCreate, db:Session = Depends(database.get_database))-> str:
    new_profile_data = profile_info.model_dump(exclude_unset=True)

    new_email = new_profile_data['email'].strip().lower()

    if db.query(models.Profile).filter(models.Profile.email == new_email).first():
        raise HTTPException(detail="E-mail already registered!", status_code=status.HTTP_409_CONFLICT)

    hashed_password:str = Hash.bcrypt(new_profile_data['password'])


    new_profile:models.Profile = models.Profile(
        name_surname = new_profile_data['name_surname'],
        email = new_email,
        password = hashed_password,
        department = new_profile_data['department'],
        semester = new_profile_data['semester']
    )
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return "Kullanıcı eklendi"




#login endpointi buraya eklenecek login olan kullanıcının girdiği password hash classının encrypt methoduyla doğrulanacak