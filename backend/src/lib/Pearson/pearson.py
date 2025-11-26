from math import sqrt
from utils.word_count import word_count

class Pearson:
  def __init__(self, centroid, blog, number_of_words):
    self.centroid = centroid
    self.blog = blog
    self.number_of_words = number_of_words
    
  def distance(self):
    sumA = 0
    sumB = 0
    sumAsq = 0
    sumBsq = 0
    pSum = 0

    for i in range(self.number_of_words):
      cntA = self.centroid.word_count(i)
      cntB = word_count(i, self.blog['words'])
      
      sumA += cntA
      sumB += cntB
      
      sumAsq += cntA**2
      sumBsq += cntB**2
      
      pSum += cntA * cntB
      
    num = pSum - (sumA * sumB / self.number_of_words)
    den = sqrt((sumAsq - sumA**2 / self.number_of_words)) * (sumBsq - sumB**2 / self.number_of_words)
    
    return 1.0 - num/den