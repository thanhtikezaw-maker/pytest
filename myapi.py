from fastapi import FastAPI, HTTPException, status, Path 
from schemas.user import User,UpdateUser 
from routers.users import router as userRouter
from routers.cats import router as catRouter
from data.users import users
app = FastAPI()

app.include_router(userRouter)
app.include_router(catRouter)

