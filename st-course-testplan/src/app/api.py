from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .auth import login

class LoginRequest(BaseModel):
    username: str
    password: str

app = FastAPI(title="Mini Auth API")

@app.post("/login")
def login_endpoint(req: LoginRequest):
    ok = login(req.username, req.password)
    if not ok:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return {"message": "Login success"}
