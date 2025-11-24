from fastapi import APIRouter
from controllers.homecontroller import HomeController

router = APIRouter()

home_controller = HomeController()

@router.get("/")
def read_root():
  return { "message": "Hello, Welcome to the backend!" }

@router.get("/blogs")
def read_blogs():
  return home_controller.blogs()