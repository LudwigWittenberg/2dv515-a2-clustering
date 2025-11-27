class Cluster:
  def __init__(self, name, num_words):
    self.name = name
    self.num_assignments = 0
    self.centroid = [0] * num_words
    self.old_assignments = []
    self.assignments = []
    
  def word_count(self, word_index):
    return self.centroid[word_index]
  
  def set_word_count(self, word_index, word_count):
    self.centroid[word_index] = word_count
    
  def assign(self, blog):
    self.assignments.append(blog)
    self.num_assignments += 1
            
  def clear_assignments(self):
    if len(self.assignments) > 0:
      old = self.assignments.copy()
      self.old_assignments.append(old)
      self.assignments = []
      self.num_assignments = 0
    
  def is_assignments_same(self):
    if len(self.old_assignments) == 0:
      return False
    
    LAST = len(self.old_assignments) - 1
    last_assignment = sorted(self.old_assignments[LAST].copy(), key=lambda x: x['_id'])
    current_assignment = sorted(self.assignments.copy(), key=lambda x: x['_id'])
    
    return last_assignment == current_assignment  