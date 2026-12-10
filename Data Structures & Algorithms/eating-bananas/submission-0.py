import math
from typing import List

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        previous_rate = 1
        rate = 1
        while True:
            count = 0
            for banana in piles:
                count += math.ceil(banana / rate)
            if count <= h:
                if previous_rate == rate or rate - 1 == previous_rate: return rate
                rate = previous_rate + (rate - previous_rate) // 2
            else:
                rate, previous_rate = rate * 2, rate