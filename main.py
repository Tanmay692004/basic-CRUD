from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from routers import users
from exceptions.user_exceptions import ( Useralreadyexists, Usernotactive, Usernotfound)

app = FastAPI()

app.include_router(users.router)

@app.exception_handler(Useralreadyexists)
async def userexistshandler(request: Request, exc: Useralreadyexists):
    return JSONResponse(status_code=400, content={"error": "user already exists"})

@app.exception_handler(Usernotactive)
async def usernotactive(request: Request, exc: Usernotactive):
    return JSONResponse(status_code=400, content={"error": " user not active"})

@app.exception_handler(Usernotfound)
async def usernotfound(request: Request, exc : Usernotfound):
    return JSONResponse(status_code=404, content={"error": "user not found"})