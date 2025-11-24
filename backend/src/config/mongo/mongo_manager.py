import pymongo
import os
from dotenv import load_dotenv
import logging
from lib.error import Error

class MongoManager:
  def __init__(self):
    load_dotenv()
    
  async def connect_to_database(self):
    logging.info("Connecting to MongoDB.")
    self.client = pymongo.MongoClient(os.getenv('DB_URL'))
    self.db = self.client['clustering']
    logging.info("Connected to MongoDB.")
    
  async def close_database(self):
    self.client.close()
    logging.info("Closed connection with MongoDB.")    
    
  def get_blogs(self):
    blogs_collection = self.db['blogs']
    blogs = list(blogs_collection.find())
    
    if len(blogs) == 0:
      raise Error('No blogs found', 404)
      
    for blog in blogs:
      blog['_id'] = str(blog['_id'])
      
    return blogs