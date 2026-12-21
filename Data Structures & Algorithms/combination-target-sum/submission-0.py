class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        if not candidates :
            return [] 
        result = [] 
        path = [] 

        def cs(start , remaining):
            if sum(path) == target:
                result.append(path.copy())

            remaining = target - sum(path)

            if remaining < 0:
                return


            for i in range(start , len(candidates)):
                path.append(candidates[i])
                cs(i , remaining)
                path.pop()

        cs(0 , target )

        return result