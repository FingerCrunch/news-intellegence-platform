from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from db import Base

class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    url = Column(String, nullable=False, unique=True)
    source = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
