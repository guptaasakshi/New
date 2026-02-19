from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
from jose import JWTError, jwt
from datetime import datetime, timedelta

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# OAuth2 setup
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# ---------------- TOKEN CREATE ----------------
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# ---------------- TOKEN VERIFY ----------------
def verify_token(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")

        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")

        return username

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

# ---------------- REQUEST MODEL ----------------
class LoginRequest(BaseModel):
    username: str
    password: str

# ---------------- ROUTES ----------------
@app.get("/test")
def test_api():
    return {"message": "Backend connected successfully 🚀"}

from fastapi.security import OAuth2PasswordRequestForm
from fastapi import Depends

@app.post("/login")
def login_user(form_data: OAuth2PasswordRequestForm = Depends()):
    if form_data.username == "admin" and form_data.password == "1234":
        access_token = create_access_token(
            data={"sub": form_data.username}
        )
        return {
            "access_token": access_token,
            "token_type": "bearer"
        }

    raise HTTPException(
        status_code=401,
        detail="Invalid credentials"
    )


class PromptRequest(BaseModel):
    prompt: str

class PromptRequest(BaseModel):
    prompt: str

@app.post("/generate")
def generate_music(data: PromptRequest, current_user: str = Depends(verify_token)):
    
    mood = data.prompt.lower()

    if "happy" in mood:
        output = "Upbeat pop melody with energetic drums 🎵"
    elif "sad" in mood:
        output = "Slow piano with emotional violin 🎻"
    elif "romantic" in mood:
        output = "Soft acoustic guitar with smooth vocals ❤️"
    else:
        output = f"Experimental AI music for mood: {data.prompt} 🎶"

    return {"output": output}


@app.get("/protected")
def protected_route(current_user: str = Depends(verify_token)):
    return {"message": f"Hello {current_user}, you are authenticated 🔐"}
