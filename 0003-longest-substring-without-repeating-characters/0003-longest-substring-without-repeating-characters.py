class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        di = {}
        left = 0
        ans = 0
        for right in (range(len(s))):
            if s[right] in di and di[s[right]] >= left:
                left = di[s[right]] +1
            di[s[right]] = right

            ans = max(ans,right-left+1)
        return ans
            
         


