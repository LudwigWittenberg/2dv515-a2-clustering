class Cluster:
  def __init__(self, name, num_words):
    self.name = name
    self.words = [0] * num_words
    self.assignments = []
    
  def word_count(self, word_index):
    return self.words[word_index]
  
  def set_word_count(self, word_index, word_count):
    self.words[word_index] = word_count
    
  def assign(self, blog):
    self.assignments.append(blog)
            
  def clear_assignments(self):
    self.assignments = []