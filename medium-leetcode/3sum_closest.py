class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums.sort()
        n = len(nums)
        min_diff = 10**5

        for i in range(n):
            first = nums[i]

            left = i + 1
            right = n - 1

            while left < right :
                sums = first + nums[left] + nums[right]

                if target == sums :
                    return target 

                if target > sums :
                    left += 1
                
                if target < sums :
                    right -= 1

                diff = abs(target - sums)

                if diff < min_diff :
                    min_diff = diff
                    act_sum = sums
                
        return act_sum

                
            

