from typing import list, Optional
from pydantic import BaseModel 

class Lesson(BaseModel):
    lesson_id: int
    topics: str
    
class Module(BaseModel):
    module_id : int
    name: str
    lessons: list[Lesson]
    
class Course(BaseModel):
    course_id: int
    title: str
    module: list[Module]
    
    
    