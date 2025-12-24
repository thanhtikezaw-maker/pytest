from typing import Optional
from pydantic import BaseModel

class User(BaseModel):
    name:str
    webSite:str
    age:int

class UpdateUser(BaseModel):
    name:Optional[str]=None
    webSite:Optional[str]=None
    age:Optional[int]=None
