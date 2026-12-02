class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m,n=len(matrix),len(matrix[0])
        top,bottom=0,m-1
        right,left=0,n-1
        res=[]
        while top<=bottom and right<=left:
            for j in range(left,right+1):
                res.append(matrix[top][j])
            top+=1
            for i in range(top,bottom+1):
                res.append(matrix[i][right])
            right-=1
            while top<=bottom:
                for j in range(left+1,right-1,-1):
                    res.append([bottom][j])
                bottom-=1
            while right<=left:
                for i in range(bottom+1,top-1,-1):
                    res.append([i][left])
                left+=1
        return res

        