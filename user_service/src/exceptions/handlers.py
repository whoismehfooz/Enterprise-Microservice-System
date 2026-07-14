from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from src.exceptions.custom_exceptions import (
                                            UserAlreadyExistException,
                                            UserNotFoundException,
                                            InvalidCredentialsException,
                                            InvalidTokenException)


def register_exception_handlers(app:FastAPI):
    @app.exception_handler(UserAlreadyExistException)
    async def user_already_exist_exeption(
        request:Request,
        exc:UserAlreadyExistException
    ):
        return JSONResponse(
            status_code=400,
            content={"message": exc.message}
        )
    
    @app.exception_handler(UserNotFoundException)
    async def user_not_found_exception(
            request:Request,
            exc:UserNotFoundException
    ):
        return JSONResponse(
            status_code=404,
            content={"message": exc.message}
        )
    
    @app.exception_handler(InvalidCredentialsException)
    async def invalid_credential_exception(
        request:Request,
        exc:InvalidCredentialsException
    ):
        return JSONResponse(
            status_code=401,
            content={"message": exc.message}
        )
    
    @app.exception_handler(InvalidTokenException)
    async def invalid_token_exception(
        request:Request,
        exc:InvalidTokenException
    ):
        return JSONResponse(
            status_code=401,
            content={"message": exc.message}
        )