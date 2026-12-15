class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        nums1[m:]= nums2
        def merge_sort(arr):
            if len(arr) <= 1:
                return arr

            mid = len(arr)//2

            left = merge_sort(arr[:mid] )
            right = merge_sort(arr[mid:])

            arr = merge(left , right)

            return arr

        def merge(left : List[int] , right:List[int]) -> List[int]:
            i = j = 0 
            result = []

            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    result.append(left[i])
                    i+=1
                else :
                    result.append(right[j])
                    j+=1 
                
            result.extend(left[i:])
            result.extend(right[j:])

            return result 

        nums1[:] = merge_sort(nums1)

        

        