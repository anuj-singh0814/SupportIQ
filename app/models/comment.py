from sqlalchemy import Column, Integer, Text, ForeignKey
from app.database import Base

class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(Integer, ForeignKey("tickets.id"))
    message = Column(Text)
    author_id = Column(Integer, ForeignKey("users.id"))
