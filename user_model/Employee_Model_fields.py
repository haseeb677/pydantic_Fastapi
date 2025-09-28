from pydantic import BaseModel, Fields  # type:ignore
from typing import Optional

class Employee(BaseModel):
    id: int
    name: str = Fields(
        ...,
        min_length=3,
        max_length=100,
        description="Employee Name",
        example= "Haseeb Ali",


    )

    department= Optional[str] = 'General'
    salery: float= Fields(... , ge=10000)


    
