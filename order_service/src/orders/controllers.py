from sqlalchemy.orm import Session

from src.orders.models import OrderModel
from src.orders.schemas import OrderCreateSchema

from src.services.user_service import verify_user_exists

from src.core.logging import logger


async def create_order_controller(order: OrderCreateSchema,db: Session,):

    logger.info("Creating Order...")

    user = await verify_user_exists(order.username)

    new_order = OrderModel(

        product_name=order.product_name,

        quantity=order.quantity,

        user_id=user["id"],

    )

    db.add(new_order)

    db.commit()

    db.refresh(new_order)

    logger.info(
        f"Order Created Successfully. Order ID: {new_order.id}"
    )

    return new_order


def get_all_orders_controller(db: Session):

    logger.info("Fetching all orders...")

    orders = db.query(OrderModel).all()

    return orders