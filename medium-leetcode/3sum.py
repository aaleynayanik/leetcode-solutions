class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        outputs = []
        nums.sort()
        
        n = len(nums)
        
        for i in range(n):
            if nums[i] > 0:
                break
                
            if i > 0 and nums[i] == nums[i-1]:
                continue
            
            left = i + 1
            right = n - 1
            
            while left < right:
                toplam = nums[i] + nums[left] + nums[right]
                
                if toplam == 0:
                    outputs.append([nums[i], nums[left], nums[right]])
                    
                    # Sol taraftaki aynı sayıları atla (Dublikat önleme)
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    # Sağ taraftaki aynı sayıları atla (Dublikat önleme)
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    
                    # Birer adım daha ilerle
                    left += 1
                    right -= 1
                    
                elif toplam < 0:
                    # Toplam çok küçükse, daha büyük bir sayı bulmak için solu sağa kaydır
                    left += 1
                else:
                    # Toplam çok büyükse, küçültmek için sağı sola kaydır
                    right -= 1
                    
        return outputs

