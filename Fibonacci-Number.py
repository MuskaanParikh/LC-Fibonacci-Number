class Solution:
    def fib(self, n: int) -> int:
       result = 1
       resultList = [0,1,1]

       for i in range(1, n-1):
        result += resultList[len(resultList)-2]
        resultList.append(result) 

        print(resultList)
       return resultList[n]