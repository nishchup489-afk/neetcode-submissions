class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        i = len(arr) - 1
        right_max = -1

        while i >= 0:
            temp = arr[i]
            arr[i] = right_max
            right_max = max(right_max, temp)

            i -= 1

        return arr


