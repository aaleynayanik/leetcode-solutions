class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        nums.sort()
        duplicate = False
        for i in range(len(nums) - 1) :
            if nums[i]==nums[i+1] :
                duplicate = True
            
        return duplicate
        