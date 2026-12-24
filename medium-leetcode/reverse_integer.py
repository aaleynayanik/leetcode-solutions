class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """

        flag = 1

        if x < 0 :
            flag = 0 
            x = -x
        
        new_list = [int(i) for i in str(x)]
        length = len(str(x))

        if new_list[length - 1] == str(0) : 
            length -= 1

        left = 0
        right = length - 1

        while left < right :
            new_list[left], new_list[right] = new_list[right], new_list[left]
            left += 1
            right -= 1

        x = 0
        x = int(''.join(map(str, new_list)))
        if flag == 0 :
            x = -x

        if (x > 2**31 - 1)or (x < -2**31):
            return 0

        return x


        
            