class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m,n=len(matrix),len(matrix[0])

        l,r=0,m*n-1

        while l<=r:
            mid=(l+r)//2
            row,col=mid//col, mid%col
            if matrix[row][col]==target:
                return True
            if matrix[row][col]<target:
                l+=1
            else:
                r-=1
        return False
        