from collections import deque
class Solution:
    def rob(self, nums: List[int]) -> int:
        one, two = 0,0

        for i in nums:  
            new = max(i + two, one)
            two = one
            one = new
        return one