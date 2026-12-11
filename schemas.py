from pydantic import BaseModel, EmailStr, Field

class RegisterIn(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8)
    role: str

class LoginIn(BaseModel):
    email: EmailStr
    password: str

class ClassroomIn(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    description: str = ""

class AssignmentIn(BaseModel):
    title: str = Field(min_length=1, max_length=160)
    description: str = ""
    due_date: str = ""
