from typing import List

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from src.database.db import get_db
from src.orders.controllers import (create_order_controller,get_all_orders_controller,)
from src.orders.schemas import (OrderCreateSchema,OrderResponseSchema)



order_router = APIRouter(prefix="/orders",tags=["Orders"])


@order_router.post("/",response_model=OrderResponseSchema,status_code=status.HTTP_201_CREATED,)
async def create_order_endpoint(order: OrderCreateSchema,db: Session = Depends(get_db)):
    return await create_order_controller(order, db)


@order_router.get("/",response_model=List[OrderResponseSchema],status_code=status.HTTP_200_OK,)
async def get_all_orders_endpoint(db: Session = Depends(get_db)):
    return get_all_orders_controller(db)