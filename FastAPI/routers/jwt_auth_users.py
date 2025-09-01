from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt, JWTError
from passlib.context import CryptContext
from datetime import datetime, timezone, timedelta

ALGORITHM = "HS256"
ACCES_TOKE_DURATION = 1
SECRET = "AJASLDJALDKJASLDKJDASlajsdlasjdlajsdlajsdlksjad"

router = APIRouter(
    prefix="/jwtauth",
    tags=["jwtauth"],
    responses={status.HTTP_404_NOT_FOUND: {"mesage":"No encontrado"}}
)

oauth2 = OAuth2PasswordBearer(tokenUrl="login")

crypt = CryptContext(schemes=["bcrypt"])

class User(BaseModel):
    username: str
    full_name: str
    email: str
    disable: bool

class UserDB(User):
    password: str

users_db = {
    "marellano": {
        "username": "marellano",
        "full_name" : "Matias Arellano",
        "email": "matias.arellano.r@gmail.com",
        "disable": False,
        "password": "$2a$12$3bvOygXlFPjxsXYXPMbRVeZbajOIj2z1hrLDoX9HdEu9m.jkQH5UC"
    },
    "marellano2": {
        "username": "marellano2",
        "full_name" : "Matias2 Arellano2",
        "email": "matias.arellano.r2@gmail.com",
        "disable": True,
        "password": "$2a$12$SkunZY4tM9lGX1qoCbWvwOJUL5F6Rj1Cxs2sL8ELWEmu7qp9LRPCe"
    }
    
}



def search_user_db(username: str):
    if username in users_db:
        return UserDB(**users_db[username])

def search_user(username: str):
    if username in users_db:
        return User(**users_db[username])
    
async def auth_user(token: str = Depends(oauth2)):
    
    exception = HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED, 
                    detail="Credenciales de autenticación invalidas",
                    headers={"WWW-Authenticate": "Bearer"}
                )

    try:

        username = jwt.decode(token, SECRET, algorithms=[ALGORITHM]).get("sub")
        if username is None:
            raise exception
        


    except JWTError:
        raise exception
    
    return search_user(username)
    
async def current_user(user: User = Depends(auth_user)):

    if user.disable:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Usuario Inactivo"
        )
    
    return user


@router.post("/login")
async def login(form: OAuth2PasswordRequestForm = Depends()):
    user_db = users_db.get(form.username)

    if not user_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="El usuario no es correcto"
        )
    user = search_user_db(form.username)

    if not crypt.verify(form.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="La contraseña no es correcta"
        )
    

    acces_token = {"sub": user.username,
                   "exp": datetime.now(timezone.utc) + timedelta(minutes=ACCES_TOKE_DURATION)}

    return {"access_token": jwt.encode(acces_token, SECRET, ALGORITHM), "token_type": "bearer"}

@router.get("/users/me")
async def me(user: User = Depends(current_user)):
    return user