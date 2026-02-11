#  py -m venv venv
# .\venv\Scripts\activate
# pip install -r requirements.txt
# uvicorn app.apiTest:app --reload

from fastapi import FastAPI, Depends, Security
from pydantic import BaseModel

app = FastAPI()

@app.get("/ash") 
def basic():
    return {"Hi ASH, sucessfully implemented backend"}

@app.get("/ash/{myAge}") #sending payload in url
def basic2(myAge : int):
    return {f"Hi ASH, your age is {myAge}"}

class basicSchema(BaseModel):
    name : str
    age : int

@app.post("/ashpost") #sending payload in body, only schema allows fast api to send it in body
def basic1(user: basicSchema):
    print(user)
    return {f"tour payload is {user.name}"}

@app.post("/asher") #without schema, payload is searched in url , http://127.0.0.1:8000/asher?name=arshikuk4@gmail.com&age=26
def basic4(name : str, age : int):
    print(name)
    return {f"Your new payload is {name}"}

