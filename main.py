from fastapi import FastAPI, Request
from utils.logging import logger

from fastapi import Depends
from sqlalchemy.orm import Session
from database import SessionLocal, init_db
from commands.handlers import CommandHandler
from queries.handlers import QueryHandler


app = FastAPI()

@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"Request: {request.method} {request.url}")
    response = await call_next(request)
    logger.info(f"Response status: {response.status_code}")
    return response


# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

init_db


@app.post("/users/")
def create_user(name: str, email: str, db: Session = Depends(get_db)):
    return CommandHandler(db).create_user(name, email)


@app.get("/users/")
def get_users(name: str = None, email: str = None, page: int = 1, page_size: int = 10, db: Session = Depends(get_db)):
    return QueryHandler(db).get_users(name, email, page, page_size)


@app.post("/products/")
def create_product(name: str, price: float, db: Session = Depends(get_db)):
    return CommandHandler(db).create_product(name, price)


@app.get("/products/")
def get_products(name: str = None, min_price: float = None, max_price: float = None, page: int = 1, page_size: int = 10, db: Session = Depends(get_db)):
    return QueryHandler(db).get_products(name, min_price, max_price, page, page_size)


@app.post("/orders/")
def create_order(user_id: int, product_id: str, quantity: int, db: Session = Depends(get_db)):
    return CommandHandler(db).create_order(user_id, product_id, quantity)


@app.get("/orders/")
def get_orders(user_id: int = None, product_id: str = None, page: int = 1, page_size: int = 10, db: Session = Depends(get_db)):
    return QueryHandler(db).get_orders(user_id, product_id, page, page_size)