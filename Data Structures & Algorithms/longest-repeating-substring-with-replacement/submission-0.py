class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0 
        count = {}
        longest = 0

        for i in range(len(s)): 
            count[s[i]] = count.get(s[i],0) + 1
            while (i - L +1) - max(count.values())>k:
                count[s[L]] -=1
                L += 1 
            
            longest = max(longest, i - L + 1)
        return longest

