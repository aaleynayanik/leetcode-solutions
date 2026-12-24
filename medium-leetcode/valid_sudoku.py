class Solution(object):
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """

        row_set = set()
        digit_counter = 0

        for row in board:
            for column in row:
                if column != "." :
                    row_set.add(column)
                    digit_counter += 1
            if (len(row_set) != digit_counter) :
                return False
            row_set.clear()
            digit_counter = 0

        col_set = set()
        num_counter = 0

        for column in range(9) :
            for row in range(9) :
                element = board[row][column]
                if element != ".":
                    col_set.add(element)
                    num_counter += 1
            if (len(col_set) != num_counter) :
                return False
            col_set.clear()
            num_counter = 0

        dic = {"0": [[0,1,2],[0,1,2]],
               "1" : [[0,1,2],[3,4,5]],
               "2" : [[0,1,2],[6,7,8]],
               "3" : [[3,4,5],[0,1,2]],
               "4" : [[3,4,5],[3,4,5]],
               "5" : [[3,4,5],[6,7,8]],
               "6" : [[6,7,8],[0,1,2]],
               "7" : [[6,7,8],[3,4,5]],
               "8" : [[6,7,8],[6,7,8]]}

        square_set = set()
        counter = 0
        for element in dic :
            rows = dic[element][0]
            columns = dic[element][1]
            for row in rows:
                for column in columns:
                    element = board[row][column]
                    if element != "." :
                        square_set.add(element)
                        counter += 1
            if counter != len(square_set) :
                return False
            square_set.clear()
            counter = 0

        return True
            


        


        

        