class Solution(object):
    def multiply(self, num1, num2):
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """

        len_first = len(num1)
        len_second = len(num2)
        counter_first = len_first - 1
        counter_second = len_second - 1

        total = 0

        for i in num1 :
            counter_second = len_second - 1
            for j in num2 :
                above_one = 10**counter_first
                above_two = 10**counter_second
                total += (int(i)*above_one) * (int(j)*above_two)
                counter_second -= 1
            counter_first -= 1
            
        return str(total)
        