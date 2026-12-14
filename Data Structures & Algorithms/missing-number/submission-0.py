class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        seen = set(nums)
        n = len(nums)
        i = 0
        for i in range(n+1):
            if i not in nums:
                return i
           
            

