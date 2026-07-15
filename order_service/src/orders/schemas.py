from datetime import datetime

from pydantic import BaseModel, ConfigDict


class OrderCreateSchema(BaseModel):

    product_name: str

    quantity: int

    username: str

    model_config = ConfigDict(from_attributes=True)


class OrderResponseSchema(BaseModel):

    id: int

    product_name: str

    quantity: int

    status: str

    user_id: int

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)