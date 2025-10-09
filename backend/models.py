from typing import List, Optional
from pydantic import BaseModel

class Personal(BaseModel):
    name: Optional[str] = None
    title: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    photo: Optional[str] = None   # URL oder data: URI; im MVP ignorieren wir Remote-URLs

class ExperienceItem(BaseModel):
    role: Optional[str] = None
    company: Optional[str] = None
    start: Optional[str] = None
    end: Optional[str] = None
    desc: Optional[str] = None

class EducationItem(BaseModel):
    degree: Optional[str] = None
    school: Optional[str] = None
    year: Optional[str] = None

class CV(BaseModel):
    design: Optional[str] = "classic"
    personal: Personal = Personal()
    summary: Optional[str] = None
    experience: List[ExperienceItem] = []
    education: List[EducationItem] = []
    skills: List[str] = []