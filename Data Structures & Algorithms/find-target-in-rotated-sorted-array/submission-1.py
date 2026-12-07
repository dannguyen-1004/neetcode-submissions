class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        split = 0


        while l < r:
            curr = (l + r)//2
            if nums[curr] > nums[r]:
                l = curr + 1
            else:
                r = curr
        split = l
        

        l = 0
        r = split - 1

        while l <= r:
            curr = (l + r)//2
            if nums[curr] == target:
                return curr
            if nums[curr] > target:
                r = curr - 1
            else:
                l = curr + 1
        
        l = split
        r = len(nums) - 1

        while l <= r:
            curr = (l + r)//2
            if nums[curr] == target:
                return curr
            if nums[curr] > target:
                r = curr - 1
            else:
                l = curr + 1
        
        return -1
        
