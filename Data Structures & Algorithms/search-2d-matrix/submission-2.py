class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        left = 0
        right = len(matrix)-1
        def bs(func,left,right):
            middle = left + (right-left+1)//2
            if left>=right:
                return left
            elif func(matrix,middle) > target:
                right = middle - 1
            else:
                left = middle
            return bs(func,left,right)
            
        
        row = bs(lambda x,y:x[y][0],left,right)
        left = 0
        right = len(matrix[0])-1
        col = bs(lambda x,y:x[row][y],left,right)

        return matrix[row][col] == target
