import sqlalchemy
from sqlalchemy import Integer, String, Boolean, Column, DateTime, ForeignKey, Text, Float, Numeric
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
from database import Base
#trigger


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, default=uuid.uuid4)
    name_surname = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    department = Column(String, nullable=True)
    semester = Column(Integer, nullable=True)



class Cafetaria_Menu(Base):
    __tablename__ = "cafetaria_menu"

    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, default=uuid.uuid4)
    date = Column(DateTime, nullable=True)
    meal_time = Column(Integer, nullable=False)
    food = Column(String, nullable=False)
    total_calories = Column(Integer, nullable=True)



class Menu_Review(Base):
    __tablename__ = "Menu_Review"

    id = Column(UUID(as_uuid=True), primary_key=True, nullable=False, default=uuid.uuid4)
    menu_id = Column(
        UUID(as_uuid=True),
        ForeignKey("Cafetaria_Menu.id"),
        nullable=False
    )
    user_id =  Column(
        UUID(as_uuid=True),
        ForeignKey("Profiles.id"),
        nullable=False
    )
    point = Column(Integer, nullable=True)
    comment = Column(String, nullable=True) #Put Endpoint'te boş yorum kontrolü yapılcak amk



