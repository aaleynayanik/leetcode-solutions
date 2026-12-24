class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """

        return_list = []
        act_list = set()

        if n == 1 :
            return_list = ["()"]
            return return_list

        if n == 2 :
            return_list = ["(())", "()()"]
            return return_list
                
        if n > 2 :
            return_list = self.generateParenthesis(n-1)
            min_list = self.generateParenthesis(n-2)
            for i in return_list :
                new_string1 = "(" + i + ")"
                new_string2 = "()" + i
                new_string3 = i + "()"
                act_list.add(new_string1)
                act_list.add(new_string2)
                act_list.add(new_string3)

            for k in range(1, n):
                left_list = self.generateParenthesis(k)
                right_list = self.generateParenthesis(n - k)
                for j1 in left_list:
                    for j2 in right_list:
                        act_list.add(j1 + j2)

        return_list = []
        for i in act_list :
            return_list.append(i)


        return return_list
        
        