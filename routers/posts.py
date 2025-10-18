# insta_clone_api/routers/posts.py
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import schemas
import database
import dependencies

from fastapi import APIRouter, Depends, HTTPException
from typing import List



router = APIRouter(prefix="/posts", tags=["Posts"])

@router.post("/", response_model=schemas.Post)
def create_post(post: schemas.PostCreate, user: schemas.User = Depends(dependencies.get_current_user)):
    post_id = len(database.fake_posts_db) + 1
    new_post = {"id": post_id, "text": post.text, "owner_id": user.id}
    database.fake_posts_db.append(new_post)
    return new_post

@router.get("/", response_model=List[schemas.Post])
def get_all_posts():
    return database.fake_posts_db

@router.delete("/{post_id}")
def delete_post(post_id: int, user: schemas.User = Depends(dependencies.get_current_user)):
    for i, post in enumerate(database.fake_posts_db):
        if post["id"] == post_id:
            if post["owner_id"] != user.id:
                raise HTTPException(status_code=403, detail="Not authorized to delete this post")
            del database.fake_posts_db[i]
            return {"message": "Post deleted"}
    raise HTTPException(status_code=404, detail="Post not found")

@router.post("/like")
def like_post(like: schemas.Like, user: schemas.User = Depends(dependencies.get_current_user)):
    database.fake_likes_db.append({"post_id": like.post_id, "user_id": user.id})
    return {"message": "Post liked"}

@router.post("/comment")
def comment_post(comment: schemas.Comment, user: schemas.User = Depends(dependencies.get_current_user)):
    database.fake_comments_db.append({"post_id": comment.post_id, "user_id": user.id, "text": comment.text})
    return {"message": "Comment added"}
