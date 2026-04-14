class Solution:
    def isPalindrome(self, s: str) -> bool:
        # we allow only alpha numeric
        temp = ""
        for i in s:
            if i.isdigit() or i.isalpha():
                temp+=i.lower()
        print(temp)
        # revere number and compare
        if temp == temp[::-1]:
            return True
        else:
            return False
        