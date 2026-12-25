class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        
        for i in range(m):
            low =0
            high = n -1
            while low <= high:
                middle = low + (high - low)//2
                if matrix[i][middle] == target:
                   return True
                if matrix[i][middle] > target:
                    high = middle - 1
                else:
                    low = middle + 1
        return False

        