from lib.Cluster.cluster import Cluster
import random
from lib.Pearson.pearson import Pearson
from config.mongo import db

###############
# Variables
###############
NUM_CLUSTERS = 5
MAX_ITERATIONS = 20
NUMBER_OF_WORDS = 0

def get_clusters():  
  blogs = db.get_blogs()
  
  global NUMBER_OF_WORDS
  NUMBER_OF_WORDS = _get_num_words(blogs[0])
  
  min_values, max_values = _get_min_max_values(blogs)
  
  clusters = _create_cluster(min_values, max_values)
  
  return _assign_blogs_to_clusters(clusters, blogs)

def _get_num_words(blog):
  words = blog['words']
  return len(words)
  
def _get_min_max_values(blogs):
  values = [None] * len(blogs[0]['words'])
  for index, word in enumerate(blogs[0]['words']):
    values[index] = word
    
  return _set_min_max_values(values, blogs)
  
def _set_min_max_values(values, blogs):
  min_values = values.copy()
  max_values = values.copy()
  
  for blog in blogs:
    words = blog['words']
    
    for index, word in enumerate(words):
      if min_values[index] > word:
        min_values[index] = word
      
      if max_values[index] < word:
        max_values[index] = word
        
  return min_values, max_values

def _create_cluster(min_values, max_values):
  clusters = []
  
  for index in range(NUM_CLUSTERS):
    CLUSTER_NAME = index + 1
    cluster = Cluster(CLUSTER_NAME, NUMBER_OF_WORDS)
    for i in range(NUMBER_OF_WORDS):
      value = random.randint(min_values[i], max_values[i])
      cluster.set_word_count(i, value)
    clusters.append(cluster)
  
  return clusters

def _assign_blogs_to_clusters(clusters, blogs):
  for _ in range(MAX_ITERATIONS):
    for cluster in clusters:
      cluster.clear_assignments()
    
    for blog in blogs:
      distance = float('inf')
      best_cluster = None
      
      # Nearest Cluster
      for cluster in clusters:
        pearson = Pearson(cluster, blog)
        cluster_distance = pearson.distance()
        
        if cluster_distance < distance:
          best_cluster = cluster
          distance = cluster_distance
      
      best_cluster.assign(blog)
    
  return clusters