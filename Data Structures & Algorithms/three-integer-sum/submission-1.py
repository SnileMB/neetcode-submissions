class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []
        nums.sort()

        for n in range(len(nums)):
            if n > 0 and nums[n] == nums[n-1]:
                continue
            L = n + 1
            R = len(nums) - 1

            while L < R:
                sum_t = nums[n] + nums[L] + nums[R]
                if sum_t > 0:
                    R -= 1
                elif sum_t < 0:
                    L += 1
                else:
                    triplets.append([nums[n], nums[L], nums[R]])
                    L += 1
                    while L < R and nums[L] == nums[L-1]:
                        L += 1
        return triplets