class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i = 0 
        k = len(nums)-1 

   

        while i <= k:
            
            if nums[i] == val:
                nums[i],nums[k] = nums[k],nums[i]
                k-=1
            else:
                i +=1
                
            

        return k+1

