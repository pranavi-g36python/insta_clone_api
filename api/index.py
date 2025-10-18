# insta_clone_api/api/index.py

from fastapi import FastAPI
from routers import posts
from mangum import Mangum


app = FastAPI(title="InstaClone API")
app.include_router(posts.router)

handler = Mangum(app)
@app.get("/")
def read_root():
    return {"message": "Welcome to InstaClone API!"}
