# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left = 1
        right = n
        res = -1

        while left <= right:
            m = (left + right) // 2

            if isBadVersion(m):
                res = m
                right = m - 1
            else:
                left = m + 1

        return res
        
