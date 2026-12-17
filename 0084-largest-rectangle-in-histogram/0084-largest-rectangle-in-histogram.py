
class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []
        m = 0

        for i in range(len(heights) + 1):
            curr = heights[i] if i < len(heights) else 0

            while stack and curr < heights[stack[-1]]:
                h = heights[stack.pop()]

                if stack:
                    w = i - stack[-1] - 1
                else:
                    w = i

                m = max(m, h * w)

            stack.append(i)

        return m
