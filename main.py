from fastapi import FastAPI
from sqlalchemy.orm import session

from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from model import Team
from schemas import TeamOut, TeamCreate, TeamUpdate
import services

app = FastAPI(title="World Cup Teams API")

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "World Cup Teams API is running"}

@app.get("/teams", response_model=list[TeamOut])
def get_teams(db: Session = Depends(get_db)):
    return services.get_all_teams(db)

@app.get("/teams/{team_id}", response_model=TeamOut)
def get_team(team_id: int, db: Session = Depends(get_db)):
    return services.get_team_by_id(db, team_id)

@app.post("/teams", response_model=TeamOut)
def create_team(team_in: TeamCreate, db: Session = Depends(get_db)):
    return services.create_team(db, team_in)

@app.put("/teams/{team_id}", response_model=TeamOut)
def update_team(team_id: int, team_in: TeamUpdate, db: Session = Depends(get_db)):
    return services.update_team(db, team_id, team_in)

@app.delete("/teams/{team_id}")
def delete_team(team_id: int, db: Session = Depends(get_db)):
    return services.delete_team(db, team_id)

@app.get("/teams/search", response_model=list[TeamOut])
def search_team(country_name: str = Query(...), db: Session = Depends(get_db)):
    return services.search_team_by_country(db, country_name)

@app.get("/teams/sort", response_model=list[TeamOut])
def sort_team(order: str = Query("desc", regex="^(asc|desc)$"), db: Session = Depends(get_db)):
    return services.sort_teams_by_group(db, order)
