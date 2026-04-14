class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans=[0]*2*len(nums)
        i = 0
        l = len(nums)
        while i <= l-1:
            ans[i] = nums[i]
            ans[i+l] = nums [i]
            i+=1
        return ans
        