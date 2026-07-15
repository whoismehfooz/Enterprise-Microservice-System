from datetime import datetime, UTC

from sqlalchemy import Column, Integer, String, DateTime

from src.database.db import Base


class OrderModel(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)

    product_name = Column(String, nullable=False)

    quantity = Column(Integer, nullable=False)

    status = Column(String, default="Pending")

    user_id = Column(Integer, nullable=False)

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(UTC)
    )