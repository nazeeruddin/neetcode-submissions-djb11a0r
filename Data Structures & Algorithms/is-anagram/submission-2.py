class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        shash = {}
        for i in s:
            if i in shash:
                shash[i] +=1
            else:
                shash[i] = 1
        for j in t:
            if j in shash:
                shash[j]-=1
            else:
                return False
        for k in shash.values():
            if k != 0:
                return False
        return True