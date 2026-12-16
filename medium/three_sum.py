# LeetCode 15
def three_sum(nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    results = []
    for i in range(len(nums) - 1):
        fixed_num = nums[i]
        left = i + 1
        right = len(nums) - 1
        if i > 0 and fixed_num == nums[i - 1]:
            continue
        target_num = -fixed_num
        while left < right:
            summed_num = nums[left] + nums[right]
            if summed_num < target_num:
                left += 1
            elif summed_num > target_num:
                right -= 1
            else:
                results.append([fixed_num, nums[left], nums[right]])
                left += 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                right -= 1
    return results


# Time: O(n^2) because n log n for sorting is dropped in n log n + n^2
# Space: O(1)
