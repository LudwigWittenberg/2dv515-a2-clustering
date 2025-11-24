import pandas as pd
from pathlib import Path
import pymongo
import os
from dotenv import load_dotenv

BASE_DIR = Path(__file__).parent
FILE = BASE_DIR / 'data' / 'blogdata.txt'

df = pd.read_csv(FILE, sep='\t')

load_dotenv()

print(os.getenv('DB_URL'))

myclient = pymongo.MongoClient(os.getenv('DB_URL'))
mydb = myclient["clustering"]
mycol =mydb['blogs']

print('Connected to mongodb')

blogs = []

print('Prepairing Data')
for index, blog in df.iterrows():
  word_freq = blog.to_list()
  word_freq.pop(0)
  blog_name = blog['Blog']
  
  blog_dict = {
    "name": blog_name,
    "words": word_freq
  }
  
  blogs.append(blog_dict)

print('Instering data')
x = mycol.insert_many(blogs)
print('Done!')