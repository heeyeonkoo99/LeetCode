class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        res=[]
        def check(i,path):
            if len(path)==k:
                res.append(path[:])
                return res
            
            for j in range(i,n+1):
                path.append(j)
                check(j+1,path)
                path.pop()

        check(1,[])
        return res