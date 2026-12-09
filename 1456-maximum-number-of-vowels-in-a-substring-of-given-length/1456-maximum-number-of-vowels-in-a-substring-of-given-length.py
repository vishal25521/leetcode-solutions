class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        se ="aeiou"
        cnt =0
        mix_cnt =0
        for i in range(k):
            if s[i] in se:
                cnt +=1
        mix_cnt =cnt
        for i in  range(k,len(s)):
            if s[i] in se:
                cnt +=1
            if s[i-k] in se:
                cnt -=1
            mix_cnt =max(cnt,mix_cnt)
        return mix_cnt