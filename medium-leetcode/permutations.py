class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        def next_permutation(a):
            n = len(a)
            # Sağdan sola, a[i] < a[i+1] olan ilk i'yi bul
            i = n - 2
            while i >= 0 and a[i] >= a[i+1]:
                i -= 1
            
            if i == -1:
                return False  # Son permütasyon, döngüyü bitir
            
            # a[i]'den büyük, sağ taraftaki en küçük elemanı bul
            j = n - 1
            while a[j] <= a[i]:
                j -= 1
            
            # Swap
            a[i], a[j] = a[j], a[i]
            
            # i+1'den sona kadar ters çevir
            a[i+1:] = a[i+1:][::-1]
            return True

        a = sorted(nums)  # En küçük permütasyondan başla
        perm = []

        while True:
            perm.append(list(a))
            if not next_permutation(a):
                break

        return perm