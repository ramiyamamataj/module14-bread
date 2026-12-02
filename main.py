from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.database import Base, engine
from app.models import Calculation, User  # noqa: F401
from app.routers import calculations, users


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Calculator BREAD Web Application",
    description="JWT-authenticated FastAPI application with full-stack calculation BREAD operations.",
    version="1.0.0",
    lifespan=lifespan,
)

templates = Jinja2Templates(directory="templates")

app.include_router(users.router)
app.include_router(calculations.router)


@app.get("/", response_class=HTMLResponse, tags=["Pages"])
def home_page(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.get("/register", response_class=HTMLResponse, tags=["Pages"])
def register_page(request: Request):
    return templates.TemplateResponse(request, "register.html")


@app.get("/login", response_class=HTMLResponse, tags=["Pages"])
def login_page(request: Request):
    return templates.TemplateResponse(request, "login.html")


@app.get("/dashboard", response_class=HTMLResponse, tags=["Pages"])
def dashboard_page(request: Request):
    return templates.TemplateResponse(request, "dashboard.html")


@app.get("/dashboard/view/{calc_id}", response_class=HTMLResponse, tags=["Pages"])
def view_calculation_page(request: Request, calc_id: str):
    return templates.TemplateResponse(request, "view_calculation.html", {"calc_id": calc_id})


@app.get("/dashboard/edit/{calc_id}", response_class=HTMLResponse, tags=["Pages"])
def edit_calculation_page(request: Request, calc_id: str):
    return templates.TemplateResponse(request, "edit_calculation.html", {"calc_id": calc_id})


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}
