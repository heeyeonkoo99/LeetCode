class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        ans=0

        for i in tokens:
            if i not in "+-*/":
                stack.append(i)
            
            else:
                if not stack:
                    return 0
                a,b=int(stack.pop()),int(stack.pop())
                if i=="+":
                    ans+=(a+b)
                elif i=="-":
                    ans+=(a-b)
                elif i=="*":
                    ans+=(a*b)
                else:
                    ans+=(a/b)
            



        return ans
        