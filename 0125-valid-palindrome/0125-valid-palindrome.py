class Solution:
    def isPalindrome(self, s: str) -> bool:
        res=[]
        for i in s:
            if i.isalnum():
                res.append(i.lower())
        print(res)
        return res==res[::-1]
        