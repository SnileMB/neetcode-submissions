from collections import deque
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        window = deque()
        total = 0 
        best = nums[0]
        for n in nums:
            window.append(n)
            total += n
            best = max(best, total)
            while total < 0:
                total -= window.popleft()
        return best
