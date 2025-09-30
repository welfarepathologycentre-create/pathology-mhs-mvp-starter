from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import Base, engine, SessionLocal
from . import models, schemas, crud, auth
from passlib.hash import bcrypt

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Pathology Management System")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/signup")
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)

@app.post("/login")
def login(data: schemas.UserLogin, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == data.username).first()
    if not user or not bcrypt.verify(data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = auth.create_token({"sub": user.username, "role": user.role})
    return {"access_token": token, "token_type": "bearer"}

@app.post("/patients")
def add_patient(patient: schemas.PatientCreate, db: Session = Depends(get_db), token: dict = Depends(auth.verify_token)):
    return crud.create_patient(db, patient)

@app.get("/health")
def health():
    return {"status": "ok"}