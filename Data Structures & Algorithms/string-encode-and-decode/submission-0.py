class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedstr = ""
        for s in strs:
            encodedstr += str(len(s)) + "#" + s
        return encodedstr
    def decode(self, s: str) -> List[str]:
        j = 0
        i=0
        result = []
        while i < len(s):
            while s[j] != "#":
                j+=1
            length = int(s[i:j])
            i = j+1
            j = length + i
            result.append(s[i:j])
            i = j
        return result