class Cluster:
  def __init__(self, name, words):
    self.name = name
    self.words = words
    
  def word_count(self, word_index):
    return self.words[word_index]
  
  def set_word_count(self, word_index, word_count):
    self.words[word_index] = word_count