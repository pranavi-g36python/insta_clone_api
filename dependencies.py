# insta_clone_api/dependencies.py

from fastapi import Header, HTTPException
from typing import Optional
from schemas import User
from database import fake_users_db

def get_current_user(x_user_id: Optional[int] = Header(None)) -> User:
    if x_user_id is None or x_user_id not in fake_users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return User(**fake_users_db[x_user_id])
