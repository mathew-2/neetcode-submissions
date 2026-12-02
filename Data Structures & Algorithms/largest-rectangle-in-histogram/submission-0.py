class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # (starting_index,Height)
        maxarea = 0
        for i,h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                index,last_height = stack.pop()
                maxarea = max(maxarea,last_height * (i - index))
                start = index

            stack.append((start,h))

        
        # the remaining height extend to the end
        for val in stack:
            maxarea = max(maxarea ,val[1]*(len(heights) - val[0]))

        return maxarea

        