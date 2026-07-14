from fastapi import FastAPI

from src.core.lifespan import lifespan
from src.middleware.request_logger import RequestLoggerMiddleware
from src.exceptions.handlers import register_exception_handlers
from src.users.routers import user_router
from src.auth.routers import auth_router

app = FastAPI(
    title="User-Serive",
    description='This api deals with user related services and part of Enterprise-Microservices-System',
    version="1.0.0",
    lifespan=lifespan)


@app.get('/health')
async def health_check():
    return {
        "status":"healthy",
        "service":"Enterprise-Microservice-System",
        "version":app.version
    }

register_exception_handlers(app)
app.add_middleware(RequestLoggerMiddleware)
app.include_router(user_router)
app.include_router(auth_router)