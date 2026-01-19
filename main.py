from fastapi import FastAPI, Depends, HTTPException
from user.user_controller import router
app = FastAPI()
app.include_router(router)