from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from src.exceptions.custom_exceptions import (
                                            UserNotFoundException,
                                            ServiceUnavailableException,
                                            ServiceAuthenticationFailedException,
                                            ServiceForbiddenException,
                                            InternalServiceException
)

def register_exception_handlers(app:FastAPI):

    @app.exception_handler(UserNotFoundException)
    async def user_not_found_exception(
            request:Request,
            exc:UserNotFoundException
    ):
        return JSONResponse(
            status_code=404,
            content={"message": exc.message})
    
    @app.exception_handler(ServiceUnavailableException)
    async def service_unavailable_exception(
            request:Request,
            exc:ServiceUnavailableException
    ):
        return JSONResponse(
            status_code=503,
            content={"message":exc.message}
        )
    
    @app.exception_handler(ServiceAuthenticationFailedException)
    async def service_authentication_failed_exception(
        reqeuest:Request,
        exc:ServiceAuthenticationFailedException
    ):
        return JSONResponse(
            status_code=401,
            content=({"message":exc.message})
        )
    
    @app.exception_handler(InternalServiceException)
    async def internal_service_exception(
        request:Request,
        exc:InternalServiceException
    ):
        return JSONResponse(
            status_code=500,
            content=({"message":exc.message})
        )
    
    @app.exception_handler(ServiceForbiddenException)
    async def service_forbidden_exception(
        request:Request,
        exc:ServiceForbiddenException
    ):
        return JSONResponse(
            status_code=403,
            content=({"message":exc.message})
        )