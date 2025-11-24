class Cluster:
  def __init__(self, name, num_words):
    self.name = name
    self.num_assignments = 0
    self.centroid = [0] * num_words
    self.assignments = []
    
  def word_count(self, word_index):
    return self.centroid[word_index]
  
  def set_word_count(self, word_index, word_count):
    self.centroid[word_index] = word_count
    
  def assign(self, blog):
    self.assignments.append(blog)
    self.num_assignments += 1
            
  def clear_assignments(self):
    self.assignments = []
    self.num_assignments = 0