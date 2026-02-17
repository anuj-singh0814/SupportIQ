from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.ticket_service import create_ticket, get_tickets

router = APIRouter(prefix="/tickets", tags=["tickets"])

@router.post("/")
def create(data: dict, db: Session = Depends(get_db)):
    return create_ticket(db, data)

@router.get("/")
def read_all(db: Session = Depends(get_db)):
    return get_tickets(db)
