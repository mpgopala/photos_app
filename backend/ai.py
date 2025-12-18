import face_recognition
import numpy as np
from sqlalchemy.orm import Session
import models
import json

TOLERANCE = 0.6

def process_faces(photo: models.Photo, db: Session):
    # Load image
    try:
        image = face_recognition.load_image_file(photo.path)
    except Exception as e:
        print(f"Could not load image {photo.path}: {e}")
        return

    # Detect faces
    face_locations = face_recognition.face_locations(image)
    face_encodings = face_recognition.face_encodings(image, face_locations)

    print(f"Found {len(face_locations)} faces in {photo.path}")

    for location, encoding in zip(face_locations, face_encodings):
        # Check if this face matches any existing person
        # This is O(N*M) where N is faces and M is people. For a local app, might be slow eventually.
        # Optimization: Compare against mean encoding of each person? Or just all faces?
        # For simplicity: Compare against all known faces in DB? No, that's too many.
        # Compare against a representative face of each person?
        
        # Let's fetch all people and their "representative" face (e.g. the first one found)
        # Or better: Store a mean encoding for the person?
        # For now, let's just iterate all people and compare with their faces.
        
        # Simple approach:
        # 1. Get all People.
        # 2. For each person, get their faces.
        # 3. Compare current encoding with all faces of that person.
        # 4. If match found, assign to person.
        # 5. If no match, create new Person.
        
        # To optimize, we can cache people encodings in memory if the app runs as a daemon.
        # For this script, we'll query.
        
        found_person = None
        
        # Get all people with faces
        people = db.query(models.Person).all()
        
        for person in people:
            # Get all face encodings for this person
            person_faces = db.query(models.Face).filter(models.Face.person_id == person.id).all()
            if not person_faces:
                continue
            
            known_encodings = [np.array(json.loads(f.encoding)) for f in person_faces]
            
            # Compare
            matches = face_recognition.compare_faces(known_encodings, encoding, tolerance=TOLERANCE)
            if True in matches:
                found_person = person
                break
        
        if not found_person:
            # Create new person
            found_person = models.Person(name=f"Person {len(people) + 1}")
            db.add(found_person)
            db.commit()
            db.refresh(found_person)
            
            # Set cover photo if not set
            if not found_person.cover_photo_id:
                found_person.cover_photo_id = photo.id
                db.commit()
        
        # Save Face
        face = models.Face(
            photo_id=photo.id,
            person_id=found_person.id,
            encoding=json.dumps(encoding.tolist()),
            location=json.dumps(location)
        )
        db.add(face)
        db.commit()

def process_all_photos(db: Session):
    photos = db.query(models.Photo).all()
    for photo in photos:
        # Check if already processed (has faces? or just check if we ran it)
        # For now, simplistic check: if photo has faces associated, skip?
        # But what if it has 0 faces? We need a flag "processed_ai".
        # Let's assume for now we just run it on all.
        # Ideally we add a column `ai_processed` to Photo.
        
        # Check if faces exist
        existing_faces = db.query(models.Face).filter(models.Face.photo_id == photo.id).count()
        if existing_faces > 0:
            continue
            
        process_faces(photo, db)
