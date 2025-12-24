from fastapi import APIRouter,Path,HTTPException,status
from schemas.user import User,UpdateUser
from data.users import users


router=APIRouter(
    prefix="/users",
    tags=["Users"])

@router.get("/")
def root():
    return {"message": "this is my fast api"}


@router.get("/{user_id}")
def get_user(
    user_id: int = Path(..., description="The Id u want to get", gt=0, lt=100)
):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User Not found")

    return users[user_id]


@router.post("/{user_id}", status_code=status.HTTP_200_OK)
def create_user(user_id: int, user: User):
    if user_id in users:
        raise HTTPException(status_code=400, detail="the id with user already exist")
    users[user_id] = user.dict()

    return user
@router.delete("/{user_id}",status_code=status.HTTP_200_OK)
def delete_user(user_id:int):
    if user_id not in users:
        raise HTTPException(status_code=400, detail="user_id not exist")
    deleted_user=users.pop(user_id)
    return {
        "message":"user deleted",
        "userId":deleted_user
    }
@router.put("/{user_id}",status_code=status.HTTP_200_OK)
def update_user(user_id:int ,user: UpdateUser):
    if user_id not in users:
        raise HTTPException(status_code=400,detail="user_id not found")
    stored_user=users[user_id]

    if user.name is not None:
        stored_user["name"]=user.name
    if user.webSite is not None:
        stored_user["webSite"]=user.webSite
    if user.age is not None:
        stored_user["age"]=user.age

    return{
        "message":"user updated partially",
            "user": stored_user,
    }
@router.get("/all",status_code=status.HTTP_200_OK)
def get_users():
    return {
        "message":"user retrieved succesfully",
        "user":users
    }

