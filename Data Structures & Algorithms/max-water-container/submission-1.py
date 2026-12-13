class Solution:
    def maxArea(self, heights: List[int]) -> int:
        best = 0

        left = 0
        right = len(heights) - 1

        while left <= right:
            cur = (right - left) * min(heights[left], heights[right])
            best = max(best, cur)
            if heights[left] < heights[right]:
                left += 1
            elif heights[left] > heights[right]:
                right -= 1
            else:
                left += 1
                right -= 1
            
        return best