# Problem No. 1
# class Solution:
#     def twoSum(self, nums: list[int], target: int) -> list[int]:
#         l, r = 0, 1
#         while l < len(nums):
#             while r < len(nums):
#                 if  nums[l] + nums[r] == target:
#                     return [l, r]
#                 r += 1
#             l += 1
#             r = l + 1


def two_sum(nums: list[int], target: int) -> list[int]:
    passed_nums = {}
    for index, value in enumerate(nums):
        if target - value in passed_nums:
            return [passed_nums[target - value], index]
        passed_nums[value] = index


# Time: O(n) because of the loop. The target - value lookup in the passed_nums set is O(1) so the loop is the most demanding cost.
# Space: O(n) because the hash map grows with the number of input
"""Because the list was not sorted, we could not use two pointers and decide which pointer we should move if the sum of the numbers is higher or lower than the target. 
That is why we needed to keep track of what values we have passed already and check if the difference between target and value exists in the passed values. We also need to remember the index of course."""


# Sorted
def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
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
