from math import sqrt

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
    
    # Maybe dont hardoce
    number_of_words = 706

    for i in range(1, number_of_words):
      cntA = self.centroid.word_count(i)
      cntB = self.blog.word_count(i)
      
      sumA += cntA
      sumB += cntB
      
      sumAsq += cntA**2
      sumBsq += cntB**2
      
      pSum += cntA * cntB
      
    num = pSum - (sumA * sumB / number_of_words)
    den = sqrt((sumAsq - sumA**2 / number_of_words)) * (sumBsq - sumB**2 / number_of_words)
    
    return 1.0 - num/den