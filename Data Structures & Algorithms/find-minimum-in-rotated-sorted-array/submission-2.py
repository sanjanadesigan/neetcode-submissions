class Solution:
    def findMin(self, nums: List[int]) -> int:
        smallest=nums[0]
        left=0
        right=len(nums)-1
        while left<=right:
            if nums[left]< nums[right]:
                smallest= min(smallest,nums[left])
            m=(left+right)//2
            smallest= min(smallest, nums[m])
            if nums[m]>=nums[left]:
                left=m+1
            else:
                right=m-1
            
        return smallest
        