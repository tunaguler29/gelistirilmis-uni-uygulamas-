from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from uuid import UUID

class ProfileCreate(BaseModel):
    name_surname:str
    email:str
    password:str
    department:str
    semester:int

class Profiles(BaseModel):
    id:UUID
    name_surname:str
    email:str
    password:str
    department:str
    semester:int

class ProfilesUpdate(BaseModel):
    password:Optional[str] = None
    department:Optional[str] = None
    semester:Optional[int] = None

class ProfileDisplay(BaseModel):
    name_surname:str
    email:str
    department:str
    semester:int
