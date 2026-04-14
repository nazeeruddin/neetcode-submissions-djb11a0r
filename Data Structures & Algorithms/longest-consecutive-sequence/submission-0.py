class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numhash = defaultdict(int)
        longest = 0
        for num in nums:
            numhash[num] +=1

        for num in nums:
            if num-1 not in numhash:
                length = 0
                while num+length in numhash:
                    length +=1
                longest = max(length,longest)
        return longest


        