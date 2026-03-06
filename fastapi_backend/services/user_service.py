from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

# Example of a simple user model
class User(BaseModel):
    username: str
    email: str
    password: str

# A mock database (in-memory for simplicity)
fake_users_db = {}

@router.post("/register")
async def register_user(user: User):
    if user.username in fake_users_db:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    fake_users_db[user.username] = user
    return {"message": "User registered successfully", "user": user}

@router.get("/users/{username}")
async def get_user(username: str):
    user = fake_users_db.get(username)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"user": user}

@router.post("/login")
async def login_user(user: User):
    if user.username not in fake_users_db or fake_users_db[user.username].password != user.password:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    
    return {"message": "Login successful"}
