from pydantic import BaseModel
from typing import List


class BasicDetails(BaseModel):
    full_name: str
    nationality: str
    current_role: str
    industry: str
    current_city_country: str


class CareerEvent(BaseModel):
    year: str
    event: str


class Profile(BaseModel):
    executive_summary: str
    basic_details: BasicDetails
    biography: str
    career_timeline: List[CareerEvent]
    education: List[str]
    interests: List[str]
    estimated_net_worth: str
    recent_news: List[str]
    references: List[str]
    missing_information: List[str]