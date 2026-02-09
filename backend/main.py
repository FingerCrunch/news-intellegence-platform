from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import List, Optional

from db import Base, engine, SessionLocal
from models import Article

app = FastAPI()

# Create tables on startup
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class ArticleCreate(BaseModel):
    title: str
    url: str
    source: Optional[str] = None

class ArticleOut(BaseModel):
    id: int
    title: str
    url: str
    source: Optional[str] = None

    class Config:
        from_attributes = True

@app.get("/")
def root():
    return {"message": "News Intelligence Platform is running 🚀"}

@app.post("/articles", response_model=ArticleOut)
def create_article(payload: ArticleCreate, db: Session = Depends(get_db)):
    existing = db.query(Article).filter(Article.url == payload.url).first()
    if existing:
        raise HTTPException(status_code=409, detail="Article with this URL already exists.")

    article = Article(title=payload.title, url=payload.url, source=payload.source)
    db.add(article)
    db.commit()
    db.refresh(article)
    return article

@app.get("/articles", response_model=List[ArticleOut])
def list_articles(db: Session = Depends(get_db)):
    return db.query(Article).order_by(Article.id.desc()).limit(50).all()
