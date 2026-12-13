# LeetCode 283
def move_zeroes(nums: list[int]) -> None:
    write = 0
    drop = 0

    for read in range(len(nums)):
        if nums[read] != drop:
            nums[write] = nums[read]
            write += 1
    while write < len(nums):
        nums[write] = 0
        write += 1


# Time: O(n) the first loop + the second loop always make up to n
# Space: O(1) no new variables needed
