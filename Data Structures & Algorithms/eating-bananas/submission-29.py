class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        high=max(piles)
        low=1
        ans=float('inf')
        while (low<=high):
            mid=((low+high)//2)
            noofhours=0
            for i in piles:
                if i<=mid:
                    noofhours+=1
                else:
                    noofhours+=(i//mid)
                    if i%mid!=0:
                        noofhours+=1
            print(low,high,mid,noofhours)
            if noofhours>h:
                low=mid+1
            else:
                ans=min(ans,mid)
                high=mid-1
        return ans




        