# LeetCode 219
def contains_nearby_duplicate(nums: list[int], k: int) -> bool:
    left = 0
    seen = set()
    for l in range(len(nums)):
        if nums[l] in seen:
            return True
        seen.add(nums[l])
        if len(seen) > k:
            seen.remove(nums[left])
            left += 1
    return False


# Time: O(n)
# Space: O(k)


def contains_nearby_duplicate_hash(nums: list[int], k: int) -> bool:
    dict_nums = {}
    for i in range(len(nums)):
        if nums[i] in dict_nums:
            if abs(dict_nums[nums[i]] - i) <= k:
                return True
            dict_nums[nums[i]] = i
        else:
            dict_nums[nums[i]] = dict_nums.get(nums[i], 0) + i
    return False


# Time: O(n^2)
# Space: O(n)
