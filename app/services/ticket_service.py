from sqlalchemy.orm import Session
from app.models.ticket import Ticket

def create_ticket(db: Session, data: dict):
    ticket = Ticket(**data)
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket

def get_tickets(db: Session):
    return db.query(Ticket).all()
