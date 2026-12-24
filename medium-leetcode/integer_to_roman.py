class Solution(object):
    def intToRoman(self, num):
        """
        :type num: int
        :rtype: str
        """

        thousands = {0 : "", 1 : "M", 2 : "MM", 3 : "MMM"}
        hundreds = {0 : "",1 : "C", 2 : "CC", 3 : "CCC", 4 : "CD", 5 : "D", 6 : "DC", 7 : "DCC", 8 : "DCCC", 9 : "CM"}
        tens = {0 : "",1 : "X", 2 : "XX", 3 : "XXX", 4 : "XL", 5 : "L", 6 : "LX", 7 : "LXX", 8 : "LXXX", 9 : "XC"}
        ones = {0 : "",1 : "I", 2 : "II", 3 : "III", 4 : "IV", 5 : "V", 6 : "VI", 7 : "VII", 8 : "VIII", 9 : "IX"}

        ths_count = num/ 1000  # kaç bin olduğu
        num= num- ths_count * 1000

        hun_count = num/ 100  # kaç yüz olduğu
        num= num- hun_count * 100

        ten_count =  num/ 10  # kaç on olduğu
        num= num- ten_count * 10

        ones_count =  num # kaç on olduğu

        return thousands[ths_count] + hundreds[hun_count] + tens[ten_count] + ones[ones_count]

