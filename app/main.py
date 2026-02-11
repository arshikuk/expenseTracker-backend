from fastapi import FastAPI, Depends, Security
from pydantic import BaseModel
# from .auth.azure import azure_scheme
# from .database import get_db
# import ollama

app = FastAPI()


@app.get("/ash")
def basic():
    return {"Hi ASH, sucessfully implemented backend"}

@app.get("/ash/{myAge}")
def basic2(myAge : int):
    return {f"Hi ASH, your age is {myAge}"}

class basicSchema(BaseModel):
    name : str
    age : int

@app.post("/ashpost")
def basic1(user: basicSchema):
    print(user)
    return {f"tour payload is {user.name}"}


# @app.get("/api/categorize")
# async def categorize(description: str, token=Security(azure_scheme)):
    
#     # Logic: The 'token' now contains the user's name and email from Azure!
#     user_email = token.get("preferred_username")
    
#     # Talk to the local AI
#     prompt = f"Categorize this bank transaction: '{description}'. Return one word."
#     response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': prompt}])
    
#     category = response['message']['content']
    
#     return {
#         "status": "success",
#         "user": user_email,
#         "ai_prediction": category
#     }