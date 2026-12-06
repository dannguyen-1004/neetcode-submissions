class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        res.append([])

        for i in range(len(nums)):
            for x in res.copy():
                res.append(x + [nums[i]])

        return res