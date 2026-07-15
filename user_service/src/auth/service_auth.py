from fastapi import Header

from src.utils.settings import settings

from src.exceptions.custom_exceptions import InvalidCredentialsException


async def verify_service_key(
    x_service_key: str = Header(...)
):

    if x_service_key != settings.SERVICE_API_KEY:
        raise InvalidCredentialsException()

    return True