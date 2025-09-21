from fastapi import FastAPI
from .routes import employees
from .database import Base, engine

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI-Assisted Employee Directory")

# Register routes
app.include_router(employees.router, prefix="/employees", tags=["employees"])
