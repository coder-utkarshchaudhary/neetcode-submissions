class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n):
            for j in range(i+1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        
        for r in matrix:
            l, h = 0, n-1
            while l<=h:
                r[l], r[h] = r[h], r[l]
                l+=1
                h-=1