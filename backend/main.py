from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List
import models, database, scanner, ai
import os
from datetime import datetime

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/scan")
def trigger_scan(path: str = "../photos", db: Session = Depends(get_db)):
    scanner.scan_directory(path, db)
    # Trigger AI processing in background or synchronously for now
    ai.process_all_photos(db)
    return {"status": "Scan complete"}

@app.get("/photos")
def get_photos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    photos = db.query(models.Photo).order_by(models.Photo.timestamp.desc()).offset(skip).limit(limit).all()
    return photos

@app.get("/timeline")
def get_timeline(db: Session = Depends(get_db)):
    # Group by Date (Year-Month-Day)
    # This is heavy to do in Python if many photos. Better to do in SQL or just return sorted list and let frontend group.
    # For now, return sorted list.
    photos = db.query(models.Photo).order_by(models.Photo.timestamp.desc()).all()
    return photos

@app.get("/people")
def get_people(db: Session = Depends(get_db)):
    people = db.query(models.Person).all()
    return people

@app.get("/people/{person_id}")
def get_person(person_id: int, db: Session = Depends(get_db)):
    person = db.query(models.Person).filter(models.Person.id == person_id).first()
    if not person:
        raise HTTPException(status_code=404, detail="Person not found")
    
    # Get photos for this person
    # Join Face -> Photo
    photos = db.query(models.Photo).join(models.Face).filter(models.Face.person_id == person_id).all()
    return {"person": person, "photos": photos}

@app.get("/moments")
def get_moments(db: Session = Depends(get_db)):
    today = datetime.now()
    # SQLite doesn't have great date functions easily accessible via standard SQLALchemy without func
    # We want photos where month = today.month and day = today.day and year != today.year
    
    # Fetch all photos (inefficient but works for local app) and filter in python
    # Or use SQL filter
    from sqlalchemy import extract
    
    photos = db.query(models.Photo).filter(
        extract('month', models.Photo.timestamp) == today.month,
        extract('day', models.Photo.timestamp) == today.day,
        extract('year', models.Photo.timestamp) != today.year
    ).all()
    
    return photos

@app.get("/image/{photo_id}")
def get_image(photo_id: int, db: Session = Depends(get_db)):
    photo = db.query(models.Photo).filter(models.Photo.id == photo_id).first()
    if not photo:
        raise HTTPException(status_code=404, detail="Photo not found")
    return FileResponse(photo.path)

@app.get("/thumbnail/{photo_id}")
def get_thumbnail(photo_id: int, db: Session = Depends(get_db)):
    photo = db.query(models.Photo).filter(models.Photo.id == photo_id).first()
    if not photo or not photo.thumbnail_path:
        raise HTTPException(status_code=404, detail="Thumbnail not found")
    return FileResponse(photo.thumbnail_path)
