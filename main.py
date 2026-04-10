from fastapi import FastAPI
from database import engine, Base
import routes
app=FastAPI(title="API OPERATION")

Base.metadata.create_all(bind=engine)

app.include_router(routes.router, prefix="/students", tags=["Students"])