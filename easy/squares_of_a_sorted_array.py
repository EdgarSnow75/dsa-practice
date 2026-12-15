# LeetCode 977
def sorted_squares(nums: list[int]) -> list[int]:
    left = 0
    right = len(nums) - 1
    for i in range(len(nums)):
        nums[i] *= nums[i]
    sorted_squares = [0] * len(nums)
    k = len(sorted_squares) - 1
    while left <= right:
        if nums[left] > nums[right]:
            sorted_squares[k] = nums[left]
            left += 1
        else:
            sorted_squares[k] = nums[right]
            right -= 1
        k -= 1
    return sorted_squares


# Time: O(n)
# Space: O(n)
