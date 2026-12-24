class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        results = []

        def backtrack(remain, curr_comb, start_index):
            if remain == 0:
                # Hedefe ulaştık, mevcut kombinasyonun bir kopyasını ekle
                results.append(list(curr_comb))
                return
            elif remain < 0:
                # Hedefi aştık, geri dön
                return

            for i in range(start_index, len(candidates)):
                # Sayıyı ekle
                curr_comb.append(candidates[i])
                # Aynı sayıyı tekrar kullanabildiğimiz için 'i' ile devam ediyoruz
                backtrack(remain - candidates[i], curr_comb, i)
                # Geri adım at (Backtrack): Son eklenen sayıyı çıkar ki diğer ihtimalleri deneyelim
                curr_comb.pop()

        backtrack(target, [], 0)
        return results