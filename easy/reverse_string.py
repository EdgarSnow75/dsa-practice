# LeetCode  344
def reverse_string(s: list[str]) -> None:
    left = 0
    right = len(s) - 1
    while left < right:
        tmp_word = s[left]
        s[left] = s[right]
        s[right] = tmp_word
        left += 1
        right -= 1
