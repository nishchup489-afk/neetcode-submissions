class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        streak = 0 
        max_streak = []
        i = len(nums)-1

        
            

        while i >= 0:
            if nums[i] == 1:
                streak += 1 
            else:
                max_streak.append(streak)
                streak = 0 
            
                
            i -=1 
        max_streak.append(streak)

        return max(max_streak)

        