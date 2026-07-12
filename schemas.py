from pydantic import BaseModel

class TeamBase(BaseModel):
    country_name: str
    coach_name: str
    group_name: str

class TeamCreate(TeamBase):
    pass

class TeamUpdate(TeamBase):
    pass

class TeamOut(TeamBase):
    id: int
    class Config:
        orm_mode = True
