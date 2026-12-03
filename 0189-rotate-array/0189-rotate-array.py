class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.

        """
        k=k%len(nums)
        s=[]
        for i in range(len(nums)-k,len(nums)):
            s.append(nums[i])
        for i in range(len(nums)-k):
            s.append(nums[i])
        for i in range(len(nums)):
            nums[i]=s[i]
