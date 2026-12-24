class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = dict()
        if len(s) != len(t) :
            return False 

        for letter in s :
            if letter in letters.keys() :
                letters[letter] += 1
            else :
                letters[letter] = 1
        print(letters)
            
        for letter in t :
            if ((letter in letters.keys()) and (letters[letter]>0)):
                letters[letter] -= 1
            else :
                return False
        print(letters)
        
        for value in letters.values():
            if value != 0 :
                print("t kısa")
                return False

        return True
        