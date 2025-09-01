from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(tags=["Usuarios"])

# py -m uvicorn main:app --reload

# Entidad User
class User(BaseModel):
    id: int
    name: str
    surname: str
    url: str
    age: int

users_lista = [User(id=1,name="Matias", surname="Arellano", url="https://procesin.cl", age=35),
         User(id=2,name="Adolfo", surname="Rebolledo", url="https://procesin.cl", age=35),
         User(id=3,name="Benjamin", surname="Arellano", url="https://procesin.cl", age=35)]



@router.get("/users")
async def users():
    return users_lista

#PATH
@router.get("/user/{id}")
async def user(id: int):
    users = filter(lambda user: user.id == id, users_lista)
    #print(list(users))
    try:    
        return list(users)[0]
    except:
        return {"error":"no se ha encontrado el usuario"}


#QUERY
@router.get("/userquery/")
async def user(id: int):
    return search_user(id)
    

# POST
@router.post("/user/", response_model=User, status_code=201)
async def user(user: User):
    if type(search_user(user.id)) == User:
        raise HTTPException(status_code=404, detail="El usuario ya existe")
        #return {"error":"El usuario ya existe"}
    
    users_lista.append(user)
    return user

# PUT
@router.put("/user/")
async def user(user: User):

    found = False

    for index, saved_user in enumerate(users_lista):
        if saved_user.id == user.id:
            users_lista[index] = user
            found = True
            
    if not found:
        return {"error": "No se ha actualizado el usuario"}
    else:
        return user
    
# DELETE
@router.delete("/user/{id}")
async def user(id: int):

    found = False

    for index, saved_user in enumerate(users_lista):
        if saved_user.id == id:
            del users_lista[index]
            found = True
    if not found:
        return {"error": "No se ha eliminado el usuario"}


def search_user(id: int):
    users = filter(lambda user: user.id == id, users_lista)
    #print(list(users))
    try:    
        return list(users)[0]
    except:
        return {"error":"no se ha encontrado el usuario"}
    

