import pymongo
import os
from dotenv import load_dotenv

# Testing
from lib.Cluster.cluster import Cluster
import random
from lib.Pearson.pearson import Pearson


load_dotenv()

myclient = pymongo.MongoClient(os.getenv('DB_URL'))
mydb = myclient["clustering"]
mycol =mydb['blogs']

blogs = list(mycol.find())

# for blog in mycol.find():
#   print(blog)
  
  
# TESTING ENVIROMENT

# GENERATED X AMOUNT OF CLUSTERS/CENTROIDS
values = [None] * len(blogs[0]['words'])
for index, word in enumerate(blogs[0]['words']):
  values[index] = word

min_values = values.copy()
max_values = values.copy()

for blog in blogs:
  words = blog['words']
  
  for index, word in enumerate(words):
  
    if min_values[index] > word:
      min_values[index] = word
    
    if max_values[index] < word:
      max_values[index] = word

NUM_CENTROIDS = 5
clusters = []
NUMBER_OF_WORDS = 706 # TODO
  
for index in range(NUM_CENTROIDS):
  cluster = Cluster(index, NUMBER_OF_WORDS)
  for i in range(NUMBER_OF_WORDS):
    value = random.randint(min_values[i], max_values[i])
    cluster.set_word_count(i, value)
  clusters.append(cluster)
  
  
# Iteration
MAX_ITERATIONS = 20
for _ in range(MAX_ITERATIONS):
  for cluster in clusters:
    cluster.clear_assignments()
  
  for blog in blogs:
    distance = float('inf')
    best = None
    
    # Nearest Cluster
    for cluster in clusters:
      pearson = Pearson(cluster, blog)
      cDist = pearson.distance()
      
      if cDist < distance:
        best = cluster
        distance = cDist  
    
    best.assign(blog)
  
for cluster in clusters:
  connected_blogs = cluster.assignments
  print('Number of connected blogs', len(connected_blogs))
  
  for blog in connected_blogs:
    print(' ', blog['name'])
  
  print()