class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS , COLS = len(matrix), len(matrix[0])

        # now we need to find the correct row
        # first we need to get the start element and end element of rows
        top, bot = 0 , ROWS-1
        while(top <= bot):
            # now we need to get the middle element which is the main in binary search 
            Mid = (top + bot) // 2
            if target > matrix[Mid][-1]:
                top+=1
            elif target < matrix[Mid][0]:
                bot-=1
            else:
                break
        

        # if the target is smaller or larger than any of the element in the matrix then returns False
        if not(top <= bot):
            return False

        
        # second While loop to select the element 
        
        row =(top + bot) // 2
        l, r = 0, COLS-1
        while(l <= r):
            Mid = (l + r) // 2

            # now we know the row but the column element needs to find 
            if(target > matrix[row][Mid]):
                l +=1
            elif(target < matrix[row][Mid]):
                r-=1
            else:
                return True
        return False


        