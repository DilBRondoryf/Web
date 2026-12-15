from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.users import router as users_router
from app.api.groups import router as groups_router


app = FastAPI(
    title="PracticePlatform API",
    version="1.0.0",
)

app.include_router(
    auth_router,
    prefix="/api/v1",
)

app.include_router(
    users_router,
    prefix="/api/v1",
)

app.include_router(
    groups_router,
    prefix="/api/v1",
)


@app.get("/")
async def root():
    return {"message": "PracticePlatform API is running"}
