class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        count=0
        for right in range(len(s)):
            while s[right] in s[left:right]:
                left+=1
            count=max(count, right-left+1)
        return count
        