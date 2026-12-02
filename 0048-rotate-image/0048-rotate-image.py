class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n=len(matrix)

        for i in range(n):
            for j in range(i):
                matrix[i],matrix[j]=matrix[j],matrix[i]
        for i in range(n):
            matrix[i].reverse()
        