class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numhash = {}
        for index,num in enumerate(nums):
            needed = target-num
            if needed in numhash:
                return [numhash[needed],index]
            else:
                numhash[num] = index