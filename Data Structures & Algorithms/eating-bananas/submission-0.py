class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles) 
        
        res = r
        while l <= r:
            Middle = ( l+ r) // 2
            Total = 0
            for i in piles:
                Total += (i + Middle - 1) // Middle 
            
            if Total <= h:
                res = Middle
                r = Middle - 1  
            else:
                l = Middle + 1
        
        return res


        