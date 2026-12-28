class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res=[]

        def dfs(left,right,path):
            if len(path)==n*2:
                res.append(path[:])
                return
            if left<right:
                dfs(left+1,right,path+"(")
            if right<n:
                dfs(left,right+1,path+")")
        return res
        