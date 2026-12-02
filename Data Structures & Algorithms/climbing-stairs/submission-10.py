class Solution:
    def climbStairs(self, n: int) -> int:
        n1=1
        n2=1
        for i in range(n):
            n1,n2=n2,n1+n2
            # print(n1,n2,n3)
        return n1 
        

