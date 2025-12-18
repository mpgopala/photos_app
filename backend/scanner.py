import os
from PIL import Image, ExifTags
from datetime import datetime
from sqlalchemy.orm import Session
import models, database
import shutil

THUMBNAIL_SIZE = (300, 300)
THUMBNAIL_DIR = "../storage/thumbnails"

def get_exif_date(image):
    try:
        exif = image._getexif()
        if not exif:
            return None
        for tag, value in exif.items():
            decoded = ExifTags.TAGS.get(tag, tag)
            if decoded == 'DateTimeOriginal':
                return datetime.strptime(value, '%Y:%m:%d %H:%M:%S')
            if decoded == 'DateTime':
                return datetime.strptime(value, '%Y:%m:%d %H:%M:%S')
    except Exception:
        pass
    return None

def generate_thumbnail(image, photo_id):
    thumb_path = os.path.join(THUMBNAIL_DIR, f"{photo_id}.jpg")
    image.thumbnail(THUMBNAIL_SIZE)
    image.save(thumb_path, "JPEG")
    return thumb_path

def scan_directory(root_dir: str, db: Session):
    # Ensure thumbnail dir exists
    os.makedirs(THUMBNAIL_DIR, exist_ok=True)
    
    supported_extensions = {'.jpg', '.jpeg', '.png', '.heic'} # Pillow might need plugins for HEIC
    
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in supported_extensions:
                full_path = os.path.abspath(os.path.join(root, file))
                
                # Check if already exists
                existing = db.query(models.Photo).filter(models.Photo.path == full_path).first()
                if existing:
                    continue
                
                try:
                    with Image.open(full_path) as img:
                        timestamp = get_exif_date(img) or datetime.fromtimestamp(os.path.getmtime(full_path))
                        width, height = img.size
                        
                        photo = models.Photo(
                            path=full_path,
                            timestamp=timestamp,
                            width=width,
                            height=height
                        )
                        db.add(photo)
                        db.commit()
                        db.refresh(photo)
                        
                        # Generate thumbnail
                        # Re-open for thumbnail to avoid issues with closed file
                        with Image.open(full_path) as thumb_img:
                             thumb_path = generate_thumbnail(thumb_img, photo.id)
                             photo.thumbnail_path = thumb_path
                             db.commit()
                             
                        print(f"Indexed: {full_path}")
                except Exception as e:
                    print(f"Error processing {full_path}: {e}")

if __name__ == "__main__":
    # For testing
    db = database.SessionLocal()
    models.Base.metadata.create_all(bind=database.engine)
    scan_directory("../photos", db)
