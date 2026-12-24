class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            # Sol tarafın (left'ten mid'e kadar) sıralı olup olmadığını kontrol et
            if nums[left] <= nums[mid]:
                # Hedef sayı bu sıralı sol aralıkta mı?
                if nums[left] <= target < nums[mid]:
                    right = mid - 1  # Sola daralt
                else:
                    left = mid + 1   # Sağa daralt
            
            # Sağ taraf sıralıdır
            else:
                # Hedef sayı bu sıralı sağ aralıkta mı?
                if nums[mid] < target <= nums[right]:
                    left = mid + 1   # Sağa daralt
                else:
                    right = mid - 1  # Sola daralt

        return -1