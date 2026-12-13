# LeetCode 11
def max_area(height: list[int]) -> int:
    max_area = 0
    left = 0
    right = len(height) - 1
    while left < right:
        width = right - left
        if height[left] < height[right]:
            lower_height = height[left]
            left += 1
        else:
            lower_height = height[right]
            right -= 1
        current_area = lower_height * width
        if current_area > max_area:
            max_area = current_area
    return max_area


# Time: O(n) We have to go through the entire array in the worst case that (len(nums) - 2, len(nums) - 1) ends up containing the most water although it is unlikely
# Space: O(1) New variables but they do not depend on the input size
# Moving the shorter side is safer in this case even if the container is not sorted because what we take is the always the water that is containable by the shorter side, so the current area with this shorter side is the best area we can get out of it. So we can move the shorter side because we already got the best of area of it at that width.
