# Leetcode 209
def min_sub_array_len(target: int, nums: list[int]) -> int:
    left = 0
    right = 0
    total = 0
    best_shortest_len = 0
    while right < len(nums):
        if total < target:
            total += nums[right]
        while total >= target and left <= right:
            if best_shortest_len == 0:
                best_shortest_len = right - left + 1
            else:
                best_shortest_len = min(best_shortest_len, right - left + 1)
            total -= nums[left]
            left += 1
        right += 1
    return best_shortest_len


# Time: O(n) 2n simplified to n: outer while loop is n + inner while loop can go all n in the worst case nums= [1, 1, 1], target = 3
# Space: O(1)
