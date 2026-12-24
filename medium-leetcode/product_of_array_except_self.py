class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        sonuc = [1] * len(nums)

        pre = 1
        post = 1

        for i in range(len(nums)):
            sonuc[i] = pre
            pre = pre * nums[i]

        for i in range(len(nums)-1, -1, -1):
            sonuc[i] *= post
            post *= nums[i]

        return sonuc
        