# LeetCode 26
def remove_duplicates(nums: list[int]) -> int:
    write = 1
    dup = nums[0]
    for read in range(1, len(nums)):
        if nums[read] != dup:
            nums[write] = nums[read]
            dup = nums[read]
            write += 1
    return write


# Time: O(n) The read pointer goes through the entire num array
# Space: O(1) In-place array modifier and no new variables
