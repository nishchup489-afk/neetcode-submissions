class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        def bucket_sort(arr):
            if not arr:
                return 
            
            n = len(arr)
            minimum = min(arr)
            maximum = max(arr)

            if minimum == maximum:
                return

            buckets = [[] for _ in range(n)]

            for nums in arr:
                index = (nums-minimum)*(n-1)// (maximum-minimum)
                buckets[index].append(nums)
            
            result = []

            for bucket in buckets:
                bucket.sort() 
                result.extend(bucket)

            arr[:] = result.copy()

        bucket_sort(nums)

        