class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        i=1
        c=1
        ans=1
        while i<len(nums):
            if nums[i] > nums[i-1]:
                c=c+1
            else:
                
                c=1
            ans=max(ans,c)
            i=i+1
        c=1
        i=1
        while i<len(nums):
            if nums[i] < nums[i-1]:
                c=c+1
            else:
                
                c=1
            ans=max(ans,c)
            i=i+1
            
        return ans