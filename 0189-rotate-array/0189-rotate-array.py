class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n=len(nums)
        k=k%n
        def reverse(l,r):
            while l<r:
                nums[l],nums[r]=nums[r],nums[l]
                l+=1
                r-=1
        reverse(0,n-1)#rev entire array 
        reverse(0,k-1)#rev till k
        reverse(k,n-1)#rev remaining elements
        