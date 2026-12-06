def longest_consecutive(nums: list[int]) -> int:
    nums_set = set(nums)
    best_count = 0
    for num in nums_set:
        count = 0
        if num - 1 not in nums_set:
            count += 1
            next_num = num + 1
            while next_num in nums_set:
                count += 1
                next_num += 1
            if count > best_count:
                best_count = count
    return best_count


# Time: O(n)

print(longest_consecutive([100, 4, 200, 1, 3, 2]))
