# insta_clone_api/main.py

from fastapi import FastAPI
from routers import posts

app = FastAPI(title="InstaClone API")

app.include_router(posts.router)
