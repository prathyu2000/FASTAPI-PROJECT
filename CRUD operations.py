from fastapi import FastAPI
from pydantic import BaseModel 

app=FastAPI()

#pydantic model
class user(BaseModel):
  name:str="guest"
  #pst 
@app.post('/name')
def route(user:user):
  
    return{"message":f"successfully post{user.name}"}

#get
@app.get('/name')
def get_user(name:str):
  
    return{"message:successfully get{name}"}
#delete 
@app.delete('/delete')
def delete_user():
  return{"message: successfully deleted"}

 
