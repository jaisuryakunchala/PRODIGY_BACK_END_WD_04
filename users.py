from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import crud, schemas
from ..cache import get_cache, set_cache, delete_cache
import time

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/")
def get_all_users(db: Session = Depends(get_db)):
    start = time.time()
    cache_key = "all_users"

    cached = get_cache(cache_key)
    if cached:
        return {"source": "cache", "time": time.time()-start, "data": cached}

    users = crud.get_users(db)
    data = [{"id": u.id, "name": u.name, "email": u.email} for u in users]

    set_cache(cache_key, data, expire=60)
    return {"source": "database", "time": time.time()-start, "data": data}


@router.post("/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = crud.create_user(db, user)
    delete_cache("all_users")  # Invalidate cache
    return new_user


@router.put("/{user_id}")
def update_user(user_id: int, user: schemas.UserCreate, db: Session = Depends(get_db)):
    updated = crud.update_user(db, user_id, user)
    delete_cache("all_users")
    return updated


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    crud.delete_user(db, user_id)
    delete_cache("all_users")
    return {"msg": "User deleted"}
