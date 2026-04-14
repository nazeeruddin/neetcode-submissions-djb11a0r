class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = n * [0]
        suffix = n * [0]
        res = n *[0]
        prefix[0] = 1 * nums[0]
        suffix[n-1] = 1 * nums[n-1]
        for i in range(1,n):
            prefix[i] = prefix[i-1] * nums[i]
        for i in range(n-2,-1,-1):
            suffix[i] = suffix[i+1] * nums[i]
        for i in range(n):
            if i == 0:
                res[i] = suffix[i+1]
            elif i == n-1:
                res[i] = prefix[i-1]
            else:
                res[i] = prefix[i-1] * suffix[i+1]
        return res