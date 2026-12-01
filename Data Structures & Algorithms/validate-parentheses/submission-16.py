class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        brackets = {"}" : "{" ,  ")" : "(","]" : "["}


        for c in s:

            if c not in brackets:
                stack.append(c)
            else:
                if len(stack)==0:
                    return False
                if stack and brackets[c] == stack[-1]:
                    stack.pop()
                else :
                    return False

        
        if len(stack)!= 0:
            return False
        else:
            return True
        
        