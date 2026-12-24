class Solution(object):
    def permuteUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        def next_permutation(a):
            n = len(a)
            i = n - 2
            while i >= 0 and a[i] >= a[i+1]:
                i -= 1
            
            if i == -1:
                return False

            j = n - 1
            while a[j] <= a[i]:
                j -= 1

            a[i], a[j] = a[j], a[i]
            
            a[i+1:] = a[i+1:][::-1]
            return True

        a = sorted(nums)
        perm = []

        while True:
            perm.append(list(a))
            if not next_permutation(a):
                break

        return perm

        
        