from fastapi import FastAPI, APIRouter
from src.core.lifespan import lifespan
from src.middleware.request_logger import RequestLoggerMiddleware
from src.orders.routers import order_router
from src.exceptions.handlers import register_exception_handlers



app = FastAPI(title='Order-Service',
            description='This api deals with order related services and part of Enterprise-Microservices-API ',
            version="1.0.0",
            lifespan=lifespan)


@app.get('/health')
async def health_check():
    return {
        'status':"healthy",
        "service":"order-service",
        "version":app.version
    }

register_exception_handlers(app)
app.add_middleware(RequestLoggerMiddleware)
app.include_router(order_router)