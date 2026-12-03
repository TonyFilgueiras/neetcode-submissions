class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left_pointer = 0
        right_pointer = len(heights) - 1
        max_area = 0
        while left_pointer < right_pointer:
            left_post = heights[left_pointer]
            right_post = heights[right_pointer]
            height = min(left_post, right_post)
            base = right_pointer - left_pointer

            area = base * height
            max_area = max(max_area, area)

            if left_post <= right_post:
                left_pointer += 1
            else:
                right_pointer -= 1



        return max_area
