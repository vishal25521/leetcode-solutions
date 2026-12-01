class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        A = 0
        H = 0
        for cur in gain:
            A += cur
            H = max(H , A)
        return H