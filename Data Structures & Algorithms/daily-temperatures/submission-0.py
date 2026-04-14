class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        tempstack = []
        result = [0]*len(temperatures)
        for index,temperature in enumerate(temperatures):
            while tempstack and temperature > tempstack[-1][0]:
                itemT , itemIndex = tempstack.pop()
                result[itemIndex]=(index-itemIndex)
            tempstack.append([temperature,index])
        return result


        