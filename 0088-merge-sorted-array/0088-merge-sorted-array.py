class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        l=0
        r=0
        temp=[]
        while l<m and r<n:
            if nums1[l]<nums2[r]:
                temp.append(nums1[l])
                l+=1
            else:
                temp.append(nums2[r])
                r+=1
            
        while l<m:
            temp.append(nums1[l])
            l+=1
        while r<n:
            temp.append(nums2[r])
            r+=1
            
        nums1[:]=temp