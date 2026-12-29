class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        l=0
        count=0
        max_len=0
        for r in range(len(nums)):
            if nums[r]==0:
                count+=1
            while count>1:
                if nums[l]==0:
                    count-=1
                l+=1
            max_len=max(max_len,r-l+1)
        return max_len