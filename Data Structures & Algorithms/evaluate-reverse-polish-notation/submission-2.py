class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numberstack = []
        for token in tokens:
            if token == "+":
                    a,b = numberstack.pop(),numberstack.pop()
                    numberstack.append(b+a)
            elif token == "-":
                    a,b = numberstack.pop(),numberstack.pop()
                    numberstack.append(b-a)
            elif token == "*":
                    a,b = numberstack.pop(),numberstack.pop()
                    numberstack.append(b*a)
            elif token == "/":
                    a,b = numberstack.pop(),numberstack.pop()
                    numberstack.append(int(float(b) / a))
            else:
                numberstack.append(int(token))
        return numberstack[-1]


        