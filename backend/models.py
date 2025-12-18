from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Table, Float, JSON
from sqlalchemy.orm import relationship
from database import Base
import datetime

album_photos = Table(
    "album_photos",
    Base.metadata,
    Column("album_id", Integer, ForeignKey("albums.id")),
    Column("photo_id", Integer, ForeignKey("photos.id")),
)

class Photo(Base):
    __tablename__ = "photos"

    id = Column(Integer, primary_key=True, index=True)
    path = Column(String, unique=True, index=True)
    thumbnail_path = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow, index=True)
    width = Column(Integer)
    height = Column(Integer)
    
    faces = relationship("Face", back_populates="photo")
    albums = relationship("Album", secondary=album_photos, back_populates="photos")

class Person(Base):
    __tablename__ = "people"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, default="Unknown")
    cover_photo_id = Column(Integer, ForeignKey("photos.id"), nullable=True)
    
    faces = relationship("Face", back_populates="person")

class Face(Base):
    __tablename__ = "faces"

    id = Column(Integer, primary_key=True, index=True)
    photo_id = Column(Integer, ForeignKey("photos.id"))
    person_id = Column(Integer, ForeignKey("people.id"), nullable=True)
    encoding = Column(JSON) # Storing as JSON list of floats
    location = Column(JSON) # [top, right, bottom, left]

    photo = relationship("Photo", back_populates="faces")
    person = relationship("Person", back_populates="faces")

class Album(Base):
    __tablename__ = "albums"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    photos = relationship("Photo", secondary=album_photos, back_populates="albums")
