from fastapi import FastAPI

from database.database import (
    Base,
    engine
)

from utils.logging_config import (
    setup_logging
)

from middleware.request_logging import (
    request_logging_middleware
)

from models.customer import Customer
from models.user import User
from models.scheduled_job import ScheduledJobLog
from models.otp import OTP
from models.session import UserSession
from models.token_blacklist import TokenBlacklist

from models.permission import (
    Permission,
    UserPermission
)

from models.tenant import Tenant
from models.tenant_customer import TenantCustomer

from models.audit_log import AuditLog
from models.approval import Approval
from models.booking import Booking

from models.inventory import (
    Product,
    InventoryReservation
)

from models.payment import Payment
from models.webhook import WebhookEvent
from models.background_task import BackgroundTask

from routers.auth_router import (
    router as auth_router
)

from routers.v1.customer_router import (
    router as customer_v1_router
)

from routers.v2.customer_router import (
    router as customer_v2_router
)

from routers.bulk_router import (
    router as bulk_router
)

from routers.duplicate_router import (
    router as duplicate_router
)

from routers.import_router import (
    router as import_router
)

from routers.export_router import (
    router as export_router
)

from routers.scheduled_job_router import (
    router as scheduled_job_router
)

from services.scheduler import (
    start_scheduler,
    stop_scheduler
)

from routers.session_router import (
    router as session_router
)

from routers.permission_router import (
    router as permission_router
)

from routers.tenant_router import (
    router as tenant_router
)

from routers.audit_log_router import (
    router as audit_log_router
)

from routers.approval_router import (
    router as approval_router
)

from routers.booking_router import (
    router as booking_router
)

from routers.inventory_router import (
    router as inventory_router
)

from routers.payment_router import (
    router as payment_router
)

from routers.webhook_router import (
    router as webhook_router
)

from routers.external_api_router import (
    router as external_api_router
)

from routers.health_router import (
    router as health_router
)

from routers.background_task_router import (
    router as background_task_router
)

Base.metadata.create_all(
    bind=engine
)

app = FastAPI(
    title="Enterprise API Development",
    description="Enterprise API Development - Modules 1 to 29",
    version="1.0.0"
)

logger = setup_logging()

app.middleware(
    "http"
)(
    request_logging_middleware
)


@app.on_event("startup")
def startup_event():

    start_scheduler()


@app.on_event("shutdown")
def shutdown_event():

    stop_scheduler()


app.include_router(
    auth_router
)

app.include_router(
    customer_v1_router,
    prefix="/api/v1"
)

app.include_router(
    customer_v2_router,
    prefix="/api/v2"
)

app.include_router(
    bulk_router,
    prefix="/api/v1"
)

app.include_router(
    duplicate_router,
    prefix="/api/v1"
)

app.include_router(
    import_router,
    prefix="/api/v1"
)

app.include_router(
    export_router,
    prefix="/api/v1"
)

app.include_router(
    scheduled_job_router,
    prefix="/api/v1"
)

app.include_router(
    session_router,
    prefix="/api/v1"
)

app.include_router(
    permission_router,
    prefix="/api/v1"
)

app.include_router(
    tenant_router,
    prefix="/api/v1"
)

app.include_router(
    audit_log_router,
    prefix="/api/v1"
)

app.include_router(
    approval_router,
    prefix="/api/v1"
)

app.include_router(
    booking_router,
    prefix="/api/v1"
)

app.include_router(
    inventory_router,
    prefix="/api/v1"
)

app.include_router(
    payment_router,
    prefix="/api/v1"
)

app.include_router(
    webhook_router,
    prefix="/api/v1"
)

app.include_router(
    external_api_router,
    prefix="/api/v1"
)

app.include_router(
    health_router,
    prefix="/api/v1"
)

app.include_router(
    background_task_router,
    prefix="/api/v1"
)


@app.get(
    "/",
    tags=["Application"]
)
def home():

    return {
        "message": "Enterprise API is running",
        "version": "1.0.0"
    }