class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []# here we will add (temp,index)

        for i,x in enumerate(temperatures):
            if not stack:
                stack.append((x,i))
            else:
                while stack and x > stack[-1][0]:
                    res[stack[-1][1]] = i - stack[-1][1]
                    stack.pop()
                stack.append((x,i))

        return res
