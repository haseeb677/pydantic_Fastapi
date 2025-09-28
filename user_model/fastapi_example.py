from fastapi import FastAPI,Depends
from pydantic import BaseModel,EmailStr #type:ignor

app=FastAPI()

class UserSignup(BaseModel):
    username:str
    email: EmailStr
    password: str
    
    
class settings(BaseModel):
    app_name: str="Fast Api App"
    admin_pannel: str= 'admin@haseeb.com'
    
def get_settings():
    return settings

@app.post('/signup')
def signup(user: UserSignup):
    return {'message': f'User{user.name} sigend up sucessfully' }

@app.get('/settings')
def get_settings_endpoints(settings: settings = Depends(get_settings)):
    return settings

