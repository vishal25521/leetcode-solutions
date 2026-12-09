class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        maxi = 0
        num_zero =0
        l =0
        for i in range(len(nums)):
            if nums[i] == 0:
                num_zero += 1
            while num_zero > k:
                if nums[l] == 0:
                    num_zero -= 1
                l += 1
            window = i-l+1
            maxi = max(maxi,window)
        return maxi
        
