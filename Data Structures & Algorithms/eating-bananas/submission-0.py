import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        
        n = max(piles)
        slowest_speed = 1
        highest_speed = n

        

        while slowest_speed <= highest_speed:
            k = (slowest_speed + highest_speed) // 2
            hour = 0 

            for pile in piles :
                hour += math.ceil(pile/k)

            if hour > h:
                slowest_speed = k+1
            else:
                highest_speed = k -1 
            

        return slowest_speed