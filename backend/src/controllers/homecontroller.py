from fastapi import HTTPException
from lib.error import Error
from service.clusterService import get_clusters
class HomeController:
  def blogs(self):
    try:
      return get_clusters()
    except Error as e:
      raise HTTPException(
        status_code=e.code or 500,
        detail=f"Failed to load message"
      )
