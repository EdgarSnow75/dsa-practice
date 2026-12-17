# LeetCode 42
def trap(height: list[int]) -> int:
    left = 0
    right = len(height) - 1
    total_rain = 0
    tallest_left = height[left]
    tallest_right = height[right]
    while left != right:
        if height[left] > tallest_left:
            tallest_left = height[left]
        if height[right] > tallest_right:
            tallest_right = height[right]
        if tallest_left < tallest_right:
            total_rain += tallest_left - height[left]
            left += 1
        else:
            total_rain += tallest_right - height[right]
            right -= 1
    return total_rain


trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1])
# Time; O(n)
# Space: O(1) a few variables
