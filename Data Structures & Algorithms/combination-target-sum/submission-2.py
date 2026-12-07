class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(arr, start, total):
            if total == target:
                res.append(arr)
            elif total < target:
                for i in range(start, len(nums)):
                    if total + nums[i] <= target:
                        dfs(arr + [nums[i]], i, total + nums[i])
                    else:
                        continue
        
        for i,num in enumerate(nums):
            dfs([num], i, num)
        
        return res
