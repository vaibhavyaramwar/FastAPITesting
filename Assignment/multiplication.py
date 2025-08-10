'''
Multiplication API with Validation
Objective:
Create a FastAPI application that exposes a POST endpoint to multiply two numbers and return the result. Ensure that the input 
is validated and both a and b should be integers.
Instructions:
Create a FastAPI application:
Define a POST endpoint at /multiply to accept two numbers, a and b.
Validate that both a and b are integers using Pydantic models.
Test the API using:
Postman (send JSON body with a and b).
curl to test the endpoint with JSON data.
Python requests for programmatic testing.
Bonus: Return an error message if the input values are not integers.
'''

from fastapi import FastAPI
from pydantic import BaseModel, field_validator

app = FastAPI()
class MultiplicationModel(BaseModel):
    a: int
    b: int

@field_validator('a', 'b',mode='after')
@app.post("/multiply")
def multiply(model: MultiplicationModel):
    if not isinstance(model.a, int) or not isinstance(model.b, int):
        raise ValueError('Expected both a and b to be integers')
    
    return model.a * model.b