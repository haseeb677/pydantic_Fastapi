from pydantic import BaseModel,ConfigDict
from typing import List
from datetime import datetime

class Address(BaseModel):
    street: str
    city: str
    zip_code: str
    
class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    createdAt: datetime
    address: Address
    tags: List[str] = []
    
    model_config=ConfigDict(
        json_encoders={datetime: lambda v:v.strftime
        ('%d-%m-%Y %H:%M:%S')}
    )
    
    
user = User(
    id=1,
    name="haseeb ali",
    email="haseeb@gmail.com",
    createdAt=datetime(2024, 3, 15, 14, 30),
    address=Address(
        street="somthing",
        city="Lahore",
        zip_code="05475",
    ),
    is_active=True,
    tags=["Premium", "Subscriber"]
)

# print(user)


# using Model_Dump -> dict

python_dic=user.model_dump()
print(python_dic)

print('========================================================')

#nusing model_dump_json 
json_str=user.model_dump_json()
print(json_str)

