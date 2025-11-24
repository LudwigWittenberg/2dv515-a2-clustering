from fastapi import HTTPException
from lib.error import Error

class HomeController:
  def index(self):
    try:
      return { "message": "Hello from the controller"}
    except Error as e:
      raise HTTPException(
        status_code=e.code or 500,
        detail=f"Failed to load message"
      )
