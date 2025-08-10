from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
@app.get("/add")
def add(a:int,b:int):
    return a + b

class SubtractionModel(BaseModel):
    a: int
    b: int

@app.post("/subtract")
def subtract(model: SubtractionModel):
    return model.a - model.b

print(add(5,6))



