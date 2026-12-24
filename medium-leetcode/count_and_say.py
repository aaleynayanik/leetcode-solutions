class Solution(object):
    def countAndSay(self, n):
        """
        :type n: int
        :rtype: str
        """
        if n == 1 :
            return "1"

        if n == 2 :
            return "11"

        else :
            counter = 1
            left = 0
            right = left + 1
            prev = self.countAndSay(n-1)
            length = len(prev)
            next_str = ""
            while (right < length) :
                if (prev[left] == prev[right]):
                    counter += 1
                    if (right == length - 1) :
                        next_str += str(counter)
                        next_str += prev[left]
                if (prev[left] != prev[right]) :
                    next_str += str(counter)
                    next_str += prev[left]
                    counter = 1
                    if (right == length - 1) :
                        next_str += str(counter)
                        next_str += prev[right]
                left += 1
                right += 1
            return next_str        