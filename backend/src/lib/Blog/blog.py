class Blog:
  def __init__(self, title, words):
    self.title = title
    self.words = words
    
  def word_count(self, word_index):
    return self.words[word_index]