from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str
    role: str = "lab_tech"

class UserLogin(BaseModel):
    username: str
    password: str

class PatientCreate(BaseModel):
    name: str
    age: int
    gender: str