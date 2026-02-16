from fastapi import FastAPI, Depends, HTTPException, status, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from jose import JWTError, jwt
from fastapi import Request
from datetime import datetime, timedelta

# ==============================
# CONFIG
# ==============================

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# ==============================
# JWT TOKEN CREATION
# ==============================

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# ==============================
# TOKEN VERIFICATION
# ==============================

from fastapi import Request

def verify_token(request: Request):
    authorization = request.headers.get("authorization")

    if not authorization:
        raise HTTPException(status_code=401, detail="Authorization header missing")

    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid token format")

    token = authorization.split(" ")[1]

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")

        if not username:
            raise HTTPException(status_code=401, detail="Invalid token")

        return username

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")


# ==============================
# REQUEST MODEL
# ==============================

class LoginRequest(BaseModel):
    username: str
    password: str

# ==============================
# APP INIT
# ==============================

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==============================
# ROUTES
# ==============================

@app.get("/test")
def test_api():
    return {"message": "Backend connected successfully 🚀"}

@app.post("/login")
def login_user(data: LoginRequest):
    if data.username == "admin" and data.password == "1234":
        access_token = create_access_token(
            data={"sub": data.username}
        )
        return {
            "success": True,
            "access_token": access_token,
            "token_type": "bearer"
        }

    return {"success": False, "message": "Invalid credentials"}

@app.get("/protected")
def protected_route(current_user: str = Depends(verify_token)):
    return {
        "message": f"Hello {current_user}, you are authenticated 🔐"
    }
