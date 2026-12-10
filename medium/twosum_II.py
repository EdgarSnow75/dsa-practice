# LeetCode 167
def two_sum(numbers: list[int], target: int) -> list[int]:
    left = 0
    right = len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total < target:
            left += 1
        elif total > target:
            right -= 1
        else:
            return [left + 1, right + 1]


# Time: O(n) because of two pointers
# Space: O(1) we do not create any new variables
"""
We can use two pointers at the ends of each side and move until they meet because this is a sorted list. In this case, we set left to 0 and right to the end.
If the combination of the numbers at both pointers is larger than the target, we must move the right pointer to the left by 1 because any combination / pair with that number on the right pointer will always be larger than the target. This is guaranteed by the fact that the number the left pointer is pointing at is the smallest number possible at the given time. If the total of the two numbers is smaller than the target, we move the left pointer in a reverse logic
"""
