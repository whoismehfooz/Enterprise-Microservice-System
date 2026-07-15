from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.database.db import Base, engine
from src.core.logging import logger
from src.orders.models import OrderModel

@asynccontextmanager
async def lifespan(app:FastAPI):

    logger.info("Application is starting....")
    Base.metadata.create_all(engine)
    logger.info("Database initialized successfully....")

    yield

    logger.info('Application is shutting down....')