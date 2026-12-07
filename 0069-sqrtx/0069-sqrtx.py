class Solution(object):
    def mySqrt(self, x):
        left = 0
        right = x
        ans = 0

        while(left<=right):
            mid = (left + right)//2

            elem =  mid*mid

            if elem == x :
                return mid
            elif elem < x:

                ans = mid
                left = mid + 1
            else:
                right = mid - 1
        
        return ans