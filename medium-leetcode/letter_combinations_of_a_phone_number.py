class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        dic = {"0" : {},
               "1" : {},
               "2" :{0 : "a", 1 : "b", 2 : "c"},
               "3" :{0 : "d", 1 : "e", 2 : "f"},
               "4" :{0 : "g", 1 : "h", 2 : "i"},
               "5" :{0 : "j", 1 : "k", 2 : "l"},
               "6" :{0 : "m", 1 : "n", 2 : "o"},
               "7" :{0 : "p", 1 : "q", 2 : "r", 3 : "s"},
               "8" :{0 : "t", 1 : "u", 2 : "v"},
               "9" :{0 : "w", 1 : "x", 2 : "y", 3 : "z"}
               }

        n = len(digits)
        return_list = []

        if n == 1 :
            return dic[digits[0]].values()

        if n == 2 :
            for item1 in dic[digits[0]].values():
                for item2 in dic[digits[1]].values():
                    return_list.append(item1 + item2)
            return return_list

        if n == 3 :
            for item1 in dic[digits[0]].values():
                for item2 in dic[digits[1]].values():
                    for item3 in dic[digits[2]].values():
                        return_list.append(item1 + item2 + item3)
            return return_list

        if n == 4 :
            for item1 in dic[digits[0]].values():
                for item2 in dic[digits[1]].values():
                    for item3 in dic[digits[2]].values():
                        for item4 in dic[digits[3]].values():
                            return_list.append(item1 + item2 + item3 + item4)
            return return_list
        