from lib.Cluster.cluster import Cluster
import random
from lib.Pearson.pearson import Pearson
from config.mongo import db
from utils.word_count import word_count

###############
# Variables
###############
NUM_CLUSTERS = 5
# MAX_ITERATIONS = 20
NUMBER_OF_WORDS = 0

def get_clusters():  
  blogs = db.get_blogs()
  
  global NUMBER_OF_WORDS
  NUMBER_OF_WORDS = _get_num_words(blogs[0])
  
  min_values, max_values = _get_min_max_values(blogs)
  
  clusters = _create_cluster(min_values, max_values)
  
  ALL_CLUSTER_SAME = False
  
  index = 0
  
  while(not ALL_CLUSTER_SAME):
    _clear_assignments(clusters)
    _assign_blogs_to_clusters(clusters, blogs)
    _recalculate_centroids(clusters)
    
    ALL_CLUSTER_SAME = _is_all_clusters_same(clusters)
    
    print(f"Iteration: {index}")
    for cluster in clusters:
      print(f"Cluster {cluster.name}, Total Blogs: {cluster.num_assignments}")
      
    print()
    
    index += 1
  
  return clusters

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
    # Just for the cluster name
    CLUSTER_NAME = index + 1
    cluster = Cluster(CLUSTER_NAME, NUMBER_OF_WORDS)
    
    for i in range(NUMBER_OF_WORDS):
      value = random.randint(min_values[i], max_values[i])
      cluster.set_word_count(i, value)
      
    clusters.append(cluster)
  
  return clusters

def _clear_assignments(clusters):
  for cluster in clusters:
    cluster.clear_assignments()

def _assign_blogs_to_clusters(clusters, blogs):
  for blog in blogs:   
    best_cluster = _find_best_cluster(clusters, blog)
    
    best_cluster.assign(blog)

def _find_best_cluster(clusters, blog):
  best_cluster = None
  distance = float('inf')
  
  for cluster in clusters:
    pearson = Pearson(cluster, blog, NUMBER_OF_WORDS)
    cluster_distance = pearson.distance()
    
    if cluster_distance < distance:
      best_cluster = cluster
      distance = cluster_distance
      
  return best_cluster

def _recalculate_centroids(clusters):
  for cluster in clusters:
    if len(cluster.assignments) == 0:
      continue
      
    for index in range(NUMBER_OF_WORDS):
      average = 0
      
      blogs = cluster.assignments
      for blog in blogs:
        blog_words = blog['words']
        average += word_count(index, blog_words)
      
      average /= len(blogs)
      
      cluster.set_word_count(index, average)

def _is_all_clusters_same(clusters):
  for cluster in clusters:
    if not cluster.is_assignments_same():
      return False
  return True