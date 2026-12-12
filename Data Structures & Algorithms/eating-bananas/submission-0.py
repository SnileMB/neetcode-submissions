class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r

        while l <= r:
            m = (l+r) //2
            time = 0
            for p in piles:
                hours = p // m          # full hours
                if p % m != 0:          # any bananas left over?
                    hours += 1
                time += hours
            if time <= h:
                res = m
                r = m - 1
            else:
                l = m +1
        return res
            

        