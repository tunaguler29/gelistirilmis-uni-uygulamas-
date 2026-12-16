from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from uuid import UUID
from .profile import Profiles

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
    