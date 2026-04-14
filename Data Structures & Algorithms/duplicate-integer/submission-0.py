class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numcount = {}
        for num in nums:
            if num in numcount:
                return True
            else:
                numcount[num] = 1
        return False
        