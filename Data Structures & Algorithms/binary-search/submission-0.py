class Solution:
    def search(self, nums: List[int], target:int) -> int:

        left = 0 
        right = len(nums)-1 
        

        while left <= right:
            mid = (left+right)//2
            root = nums[mid]

            if target <root:
                right = mid-1

            elif target > root:
                left = mid+1 
            elif target == root:
                return mid 
            
        return -1

    