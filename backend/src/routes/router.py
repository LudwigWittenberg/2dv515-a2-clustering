from fastapi import APIRouter
from controllers.homecontroller import HomeController

router = APIRouter()

home_controller = HomeController()

@router.get("/")
def read_root():
  return { "message": "Hello, Welcome to the backend!" }

@router.get("/home")
def read_root():
  return home_controller.index()