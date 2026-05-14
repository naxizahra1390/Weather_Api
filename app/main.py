from fastapi import FastAPI
from fastapi.openapi.docs import get_swagger_ui_html, get_swagger_ui_oauth2_redirect_html
from app.database import Base, engine

# Routers
from app.router.city import router as city_router
from app.router.current_weather import router as current_weather_router
from app.router.forecasts import router as forecasts_router

# Create DB tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app (only ONCE)
app = FastAPI(
    title="My Shopmanagement",
    version="1.0.0",
    description="Welcome to my shop",
    docs_url=None,        # disable default docs
    redoc_url=None        # disable default redoc
)

# Custom Swagger UI (local, NO CDN)
@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui():
    return get_swagger_ui_html(
        openapi_url="/openapi.json",
        title="Swagger UI",
        oauth2_redirect_url="/docs/oauth2-redirect"
    )

@app.get("/docs/oauth2-redirect", include_in_schema=False)
async def swagger_redirect():
    return get_swagger_ui_oauth2_redirect_html()

# Root route
@app.get("/")
def root():
    return {"message": "Welcome to Weather API"}

# Routers
app.include_router(city_router)
app.include_router(current_weather_router)
app.include_router(forecasts_router)
