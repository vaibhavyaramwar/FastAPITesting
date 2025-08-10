from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db = {
    1: {"name": "Vaibhav", "age": 30},
    2: {"name": "Sagar", "age": 25},
    3: {"name": "Ankit", "age": 28}    
}

class User(BaseModel):
    name: str
    age: int

@app.put("/api/v1/user/{user_id}")
def user_update(User: User, user_id: int):
    if user_id in user_db:
        user_db[user_id] = User.dict()
        return {"message": "User updated successfully", "user": user_db[user_id]}
    else:
        return {"message": "User not found", "user_id": user_id}

@app.get("/api/v1/user/{user_id}")
def get_user(user_id: int):
    return user_db.get(user_id, {"message": "User not found", "user_id": user_id})

@app.delete("/api/v1/user/{user_id}")
def delete_user(user_id: int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message": "User deleted successfully"}
    else:
        return {"message": "User not found", "user_id": user_id}

@app.get("/api/v1/users")
def get_all_users():
    return user_db
