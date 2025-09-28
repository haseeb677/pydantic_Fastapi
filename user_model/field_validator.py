from pydantic import BaseMOdel, Field_validator,model_validator,computed_field #type:ignore

class User(BaseMOdel):
    username: str


    @Field_validator('username')
    def username_lenght(cls, v):
        if len(v)<4:
            raise ValueError("User name must be atleast 4 characters")
        return v
    
class SignupData(BaseMOdel):
    password:str
    confirm_password: str

    @model_validator(model_validator)
    def password_match(cls,values):
        if values.password != values.confirm:
            raise ValueError("Password do not match")
        return values
    
class product(BaseMOdel):
    price : float
    quantity: int 


    @computed_field
    @property

    def total_price(self) ->float:
        return self.price * self.quantity
    

    
        
        