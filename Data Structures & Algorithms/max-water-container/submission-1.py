class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxAreaCalc = 0
        left, right = 0, len(heights)-1
        while left < right:
            area = (right - left) * min(heights[left], heights[right])
            if area > maxAreaCalc:
                maxAreaCalc = area
            
            if heights[right] > heights[left]:
                left += 1
            else:
                right -= 1

        return maxAreaCalc