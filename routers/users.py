from fastapi import APIRouter
from schemas.user_schema import User
from exceptions.user_exceptions import( Useralreadyexists,  Usernotactive,  Usernotfound,)


router  = APIRouter(prefix="/users", tags=["Users"])

fake_db = {}

@router.post("/")
async def create_user(user: User):
    if user.email in fake_db:
        raise Useralreadyexists()
    
    fake_db[user.email] = user
    return {"message": "user created", "user": user}

@router.get("/{email}")
async def get_user(email:str):
    if email not in fake_db:
        raise Usernotfound()
    user = fake_db[email]
    
    if not user.is_active:
        raise Usernotactive()
    
    return {"user": user}

@router.put("/{email}")
async def update_user(email:str, updated_data: User):
    if email not in fake_db:
        raise Usernotfound()
    fake_db[email] = updated_data
    return {"message": "user updated", "user": updated_data}

@router.delete("/{email}")
async def delete_user(email:str):
    if email not in fake_db:
        raise Usernotfound()
    del fake_db[email]
    return {"message": "user deleted"}

@router.get("/")
async def list_users():
    return {"users": list(fake_db.values())}