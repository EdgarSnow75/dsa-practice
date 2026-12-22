# Leetcode 75
def sort_colors(nums: list[int]) -> None:
    low = 0
    mid = 0
    high = len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            tmp = nums[mid]
            nums[mid] = nums[low]
            nums[low] = tmp
            low += 1
            mid += 1
        elif nums[mid] == 2:
            tmp = nums[mid]
            nums[mid] = nums[high]
            nums[high] = tmp
            high -= 1
        else:
            mid += 1


# Time: O(n)
# Space: O(1)
