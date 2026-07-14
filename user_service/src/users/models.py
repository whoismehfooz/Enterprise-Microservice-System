from datetime import datetime, UTC
from src.database.db import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime



class UserModel(Base):
    __tablename__ = 'users'

    id = Column(Integer,primary_key=True,index=True)

    username = Column(Integer, unique=True, nullable=False, index=True)

    email = Column(String, unique=True, nullable=False, index=True)

    hashed_password = Column(String, nullable=False)

    is_active = Column(Boolean, default=True)

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(UTC)
    )
