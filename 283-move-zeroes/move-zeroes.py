class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        insertIndex = 0
        
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[insertIndex] = nums[i]
                insertIndex += 1

        while insertIndex != len(nums):
            nums[insertIndex] = 0
            insertIndex += 1

        