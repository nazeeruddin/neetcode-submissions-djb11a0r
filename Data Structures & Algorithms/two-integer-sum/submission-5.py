class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numhash = {}
        i,j = 0,0
        while i < len(nums):
            if target-nums[i] in numhash:
                return [numhash[target-nums[i]],i]
            else:
                numhash[nums[i]] = i
            i+=1
        
