# Leetcode 680
def valid_palindrome(s: str) -> bool:
    left = 0
    right = len(s) - 1
    while left <= right and s[left] == s[right]:
        left += 1
        right -= 1
    if left == right:
        return True
    else:
        left_sec = is_palindrome(s, left + 1, right)
        right_sec = is_palindrome(s, left, right - 1)
        if left_sec or right_sec:
            return True
        return False


def is_palindrome(s, left, right) -> bool:
    while left <= right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


# Time: O(n)
# Space: O(1)
