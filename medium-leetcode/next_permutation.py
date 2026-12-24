class Solution(object):
    def nextPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        # 1. Find the pivot (first element from right that is smaller than its neighbor)
        pivot = -1
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                pivot = i
                break # We need the RIGHTMOST pivot
        
        if pivot == -1:
            # Entire list is in descending order, just reverse it
            nums.reverse()
            return

        # 2. Find the rightmost element larger than the pivot
        for j in range(len(nums) - 1, pivot, -1):
            if nums[j] > nums[pivot]:
                # 3. Swap them
                nums[pivot], nums[j] = nums[j], nums[pivot]
                break

        # 4. Reverse the suffix (everything after the pivot)
        # We do this in-place using a two-pointer approach
        left, right = pivot + 1, len(nums) - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1