# LeetCode 392
def is_subsequence(s: str, t: str) -> bool:
    s_pointer = 0
    t_pointer = 0
    found_words = ""
    while s_pointer < len(s) and t_pointer < len(t):
        if s[s_pointer] == t[t_pointer]:
            found_words += t[t_pointer]
            s_pointer += 1
        t_pointer += 1
    if found_words == s:
        return True
    return False


# Time: O(n[t])
# Space: O(n[s])
