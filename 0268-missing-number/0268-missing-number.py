class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # l=min(nums)
        # m=max(nums)
        # if len(nums)==1:
        #     if nums[0]>0:
        #         return nums[0]-1
        #     else:
        #         return 1
        # if m-l+1 ==len(nums):
        #     return m+1
        # else:
        #     for i in range(l,m+1):
        #         if i not in nums:
        #             return i


        # p=set(nums)
        # for i in range(len(nums)+1):
        #     if i not in p:
        #         return i

        r=len(nums)
        for i,v in enumerate(nums):
            r^=i^v
        return r