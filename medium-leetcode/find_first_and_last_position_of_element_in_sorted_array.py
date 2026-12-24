class Solution(object):
    def searchRange(self, nums, target):
        def findBound(isFirst):
            left, right = 0, len(nums) - 1
            bound = -1
            
            while left <= right:
                mid = (left + right) // 2
                
                if nums[mid] == target:
                    bound = mid
                    if isFirst:
                        # En solu arıyorsak, sola bakmaya devam et
                        right = mid - 1
                    else:
                        # En sağı arıyorsak, sağa bakmaya devam et
                        left = mid + 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return bound

        start = findBound(True)
        # Eğer başlangıç yoksa, bitişi aramaya gerek de yoktur
        if start == -1:
            return [-1, -1]
        
        end = findBound(False)
        return [start, end]