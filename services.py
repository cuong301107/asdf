

from sqlalchemy.orm import Session
from fastapi import HTTPException
from model import Team
from schemas import TeamCreate, TeamUpdate

def get_all_teams(db: Session):
    return db.query(Team).all()

def get_team_by_id(db: Session, team_id: int):
    team = db.query(Team).filter(Team.id == team_id).first()
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    return team

def create_team(db: Session, team_in: TeamCreate):
    team = Team(**team_in.dict())
    db.add(team)
    db.commit()
    db.refresh(team)
    return team

def update_team(db: Session, team_id: int, team_in: TeamUpdate):
    team = db.query(Team).filter(Team.id == team_id).first()
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    for key, value in team_in.dict().items():
        setattr(team, key, value)
    db.commit()
    db.refresh(team)
    return team

def delete_team(db: Session, team_id: int):
    team = db.query(Team).filter(Team.id == team_id).first()
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    db.delete(team)
    db.commit()
    return {"message": "Deleted successfully"}

def search_team_by_country(db: Session, keyword: str):
    return db.query(Team).filter(Team.country_name.like(f"%{keyword}%")).all()

def sort_teams_by_group(db: Session, order: str = "desc"):
    if order == "asc":
        return db.query(Team).order_by(Team.group_name.asc()).all()
    return db.query(Team).order_by(Team.group_name.desc()).all()
