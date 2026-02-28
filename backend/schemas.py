from pydantic import BaseModel

class TodoCreate(BaseModel):
    text: str

class TodoUpdate(BaseModel):
    completed: bool

class TodoResponse(BaseModel):
    id: int
    text: str
    completed: bool

    class Config:
        from_attributes = True