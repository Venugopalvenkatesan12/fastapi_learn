from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import JSONResponse

app = FastAPI()

class User(BaseModel):
    id: int
    name: str
    age: int
    email: str

users = [User(id=1, name="Alice", age=30, email="alice@example.com"),
        User(id=2, name="Bob", age=25, email="bob@example.com"),
        User(id=3, name="Charlie", age=35, email="charlie@example.com"),
        User(id=4, name="David", age=28, email="david@example.com")]

api_key = "mysecretkey"

@app.middleware("http")
async def api_key_middleware(request, call_next):
    if request.url.path.startswith("/users"):
        key = request.headers.get("API-Key")
        if key != api_key:
            return JSONResponse(content={"message": "Unauthorized"}, status_code=401)
    response = await call_next(request)
    return response

@app.get("/welcome")
def welcome():
    return {"message": "Welcome to the fast API!"}

@app.get("/users")
def get_users():
    return users

@app.get("/users/{user_id}")
def get_user(user_id: int):    
    return users[user_id - 1]

@app.post("/users")
def create_user(user: User):
    users.append(user)
    return {"message": "User created successfully", "user": user}
