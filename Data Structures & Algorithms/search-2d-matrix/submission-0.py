class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = len(matrix)
        col = len(matrix[0])
        left = 0 
        right = ( row * col) -1 

        if row == 0:
            return False 

        while left <= right:
            mid = (left + right)//2

            root = matrix[mid//col][mid%col]

            if target < root:
                right = mid -1 
            elif target > root:
                left = mid + 1 
            else:
                return True 
            
        return False



        
        