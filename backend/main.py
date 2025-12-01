from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow frontend to access API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Fake DB for demo
fake_users_db = {
    "test@example.com": {"email": "test@example.com", "password": "1234", "name": "Test User"}
}

# Dashboard data
dashboard_data = {"total_users": 10, "active_tasks": 5, "messages": 3}

# Schemas
class LoginRequest(BaseModel):
    email: str
    password: str

# Login API
@app.post("/login")
def login(req: LoginRequest):
    user = fake_users_db.get(req.email)
    if not user or user["password"] != req.password:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return {"status": "success", "user": {"email": user["email"], "name": user["name"]}}

# Dashboard API
@app.get("/dashboard")
def get_dashboard():
    return {"status": "success", "data": dashboard_data}



