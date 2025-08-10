'''
Create a FastAPI application that exposes a POST endpoint to register a user. The API should accept a JSON body with a username, email, and password. The application should validate the input, ensuring the email is in the correct format and the password has at least 8 characters.
Instructions:
Create a FastAPI application:
Define a POST method at /register to accept the user's username, email, and password in JSON format.
Use Pydantic validation to ensure the email is a valid email format and the password has a minimum length of 8 characters.
Return a success message if registration is successful.
Test the API using:
Postman to register a new user.
curl to test the registration endpoint with valid and invalid data.
Python requests to test user registration programmatically.
'''
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

class UserRegistrationModel(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8)

@app.post("/register")
def register_user(user: UserRegistrationModel):
    # Here you would typically save the user to a database
    return {"message": "User registered successfully", "user": user.username}
'''
Test the API using:
Postman to register a new user.
curl to test the registration endpoint with valid and invalid data. 
Python requests to test user registration programmatically.
'''