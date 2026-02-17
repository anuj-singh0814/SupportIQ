from fastapi import FastAPI
from app.database import Base, engine
from app.routes import auth, tickets, ai

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SupportIQ")

app.include_router(auth.router)
app.include_router(tickets.router)
app.include_router(ai.router)
