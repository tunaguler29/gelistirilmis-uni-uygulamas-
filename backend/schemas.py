from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from uuid import UUID

class ProfilesCreate(BaseModel):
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

class Cafetaria_Menu_Create(BaseModel):
    date:datetime
    meal_time:int
    food:str
    total_calories:int

class Cafetaria_Menu(BaseModel):
    id:UUID
    date:datetime
    meal_time:int
    food:str
    total_calories:int


class Menu_Review_Create(BaseModel):
    menu_id:Cafetaria_Menu
    profile_id:Profiles
    point:int
    comment:str
    


