from fastapi import FastAPI
from app.modules.books.routes.BookRoutes import router as BookRouter
from app.config.db import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(BookRouter)

@app.get("/")
def hello():
    return {"Helloooo"}