from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from app.middlewar import request_logging_middleware
from app.routers.user_rotuers import router
from fastapi.middleware.cors import CORSMiddleware
from app.routers.patient_router import router as patient_router
from app.routers.doctor_router import router as doctor_router
from app.routers.frontend_router import router as frontend_router
from app.routers.doctor_availability_router import (
    router as doctor_availability_router,
)
from app.routers.appointment_router import (
    router as appointment_router,
)
from app.exception import (
    http_exception_handler,
    validation_exception_handler,
    
    general_exception_handler
)
from app.routers.auth import router as auth_router
from app.routers.user_rotuers import router as user_router
from app.routers.admin import router as admin_router
from app.config import CORS_ORIGINS
from fastapi.staticfiles import StaticFiles

app=FastAPI()

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)



app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.middleware("http")(request_logging_middleware)

app.add_exception_handler(
    StarletteHTTPException,
    http_exception_handler
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

app.add_exception_handler(
    Exception,
    general_exception_handler
)

app.include_router(
    auth_router,
    prefix="/api/v1/auth",
    tags=["Auth"]
)

app.include_router(
    user_router,
    prefix="/api/v1/users",
    tags=["Users"]
)

app.include_router(
    admin_router,
    prefix="/api/v1/admin",
    tags=["Admin"]
)

app.include_router(
    patient_router,
    prefix="/api/v1/patient",
    tags=["Patient"],
)

app.include_router(
    doctor_router,
    prefix="/api/v1/doctor",
    tags=["Doctor"],
)

app.include_router(
    doctor_availability_router,
    prefix="/api/v1/availability",
    tags=["Doctor Availability"],
)

app.include_router(
    appointment_router,
    prefix="/api/v1/appointments",
    tags=["Appointments"],
)

app.include_router(frontend_router)