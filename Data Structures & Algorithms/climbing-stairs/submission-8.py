class Solution:
    def climbStairs(self, n: int) -> int:
        dp=[0]*n
        n1=1
        n2=1
        for i in range(2,n+1):
            n1,n2=n2,n1+n2
            
            # print(n1,n2,n3)
        return n2

