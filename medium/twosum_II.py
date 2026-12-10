# LeetCode 167
def two_sum(numbers: list[int], target: int) -> list[int]:
    left = 0
    right = len(numbers) - 1
    while left < right:
        if numbers[left] + numbers[right] < target:
            left += 1
            continue
        elif numbers[left] + numbers[right] > target:
            right -= 1
            continue
        else:
            return [left + 1, right + 1]


# Time: O(n) because of two pointers
# Space: O(1) we do not create any new variables
