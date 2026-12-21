# LeetCode 643
def find_max_average(nums: list[int], k: int) -> float:
    left = 0
    right = k
    current_sum = 0
    for i in range(k):
        current_sum += nums[i]
    max_avg = current_sum / k
    while right < len(nums):
        current_sum -= nums[left]
        current_sum += nums[right]
        left += 1
        right += 1
        new_avg = current_sum / k
        if max_avg < new_avg:
            max_avg = new_avg
    return max_avg


# Time: O(n)
# Space: O(1)
