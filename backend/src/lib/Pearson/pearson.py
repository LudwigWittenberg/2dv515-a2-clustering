from math import sqrt
from lib.Blog.word_count import word_count

class Pearson:
  def __init__(self, centroid, blog):
    self.centroid = centroid
    self.blog = blog
    
  def distance(self):
    # Variables
    sumA = 0
    sumB = 0
    sumAsq = 0
    sumBsq = 0
    pSum = 0
    
    # TODO Maybe dont hardoce
    number_of_words = 706

    for i in range(1, number_of_words):
      # TODO FIX THIS
      cntA = self.centroid.word_count(i)
      cntB = word_count(i, self.blog['words'])
      
      sumA += cntA
      sumB += cntB
      
      sumAsq += cntA**2
      sumBsq += cntB**2
      
      pSum += cntA * cntB
      
    num = pSum - (sumA * sumB / number_of_words)
    den = sqrt((sumAsq - sumA**2 / number_of_words)) * (sumBsq - sumB**2 / number_of_words)
    
    return 1.0 - num/den