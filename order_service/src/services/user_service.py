import httpx

from src.utils.settings import settings
from src.core.logging import logger

from src.exceptions.custom_exceptions import (
    UserNotFoundException,
    ServiceUnavailableException,
    ServiceAuthenticationFailedException,
    ServiceForbiddenException,
    InternalServiceException,
)


async def verify_user_exists(username: str):

    logger.info(f"Calling User Service for user: {username}")

    try:

        async with httpx.AsyncClient(timeout=5.0) as client:

            response = await client.get(

                f"{settings.USER_SERVICE_URL}/users/{username}",

                headers={
                    "X-Service-Key": settings.SERVICE_API_KEY
                }

            )

        logger.info(
            f"User Service responded with status {response.status_code}"
        )


        if response.status_code == 401:
            raise ServiceAuthenticationFailedException()

        if response.status_code == 403:
            raise ServiceForbiddenException()
        
        if response.status_code == 404:
            raise UserNotFoundException()

        if response.status_code >= 500:
            raise InternalServiceException()


        data = response.json()

        return {
            "id":data["id"],
            "username":data["username"]
        }

    except httpx.TimeoutException:

        logger.error("User Service request timed out.")

        raise ServiceUnavailableException()

    except httpx.RequestError:

        logger.error("Unable to connect to User Service.")

        raise ServiceUnavailableException()