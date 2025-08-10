'''
Simple Calculator API
Objective:
Create a FastAPI application that acts as a simple calculator and exposes endpoints to handle addition, subtraction, multiplication, and division.
Instructions:
Create a FastAPI application:
Expose a POST method at /calculator to handle four operations: addition, subtraction, multiplication, and division.
Accept two numbers and an operation type (add, subtract, multiply, divide) as JSON input.
Return the result of the operation.
Test the API using:
Postman to test the calculator API.
curl to test each operation (addition, subtraction, multiplication, and division).
Python requests to send requests and receive responses.
Bonus: Handle division by zero gracefully and return a custom error message.
'''

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class CalculatorModel(BaseModel):
    a: float
    b: float
    operation: str

@app.post("/calculator")
def calculator(model: CalculatorModel):
    if model.operation == "add":
        return {"result": model.a + model.b}
    elif model.operation == "subtract":
        return {"result": model.a - model.b}
    elif model.operation == "multiply":
        return {"result": model.a * model.b}
    elif model.operation == "divide":
        if model.b == 0:
            raise HTTPException(status_code=400, detail="Division by zero is not allowed")
        return {"result": model.a / model.b}
    else:
        raise HTTPException(status_code=400, detail="Invalid operation. Use add, subtract, multiply, or divide.")

'''
multiply(a,b) should return the product of a and b.
Create a request to test API using Programmatic testing with Python requests.
import requests
response = requests.post("http://localhost:8000/multiply", json={"a": 5, "b": 6})
print(response.json())  # Should print 30 if the API is running and inputs are valid
'''