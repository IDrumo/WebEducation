def makeSmallestPalindrome(self, s: str) -> str:
    l, r = 0, len(s) - 1
    s_new = ""
    while l < r:
        if s[l] == s[r]:
            s_new += s[l]
        else:
            s_new += min(s[l], s[r])
        l += 1
        r -= 1
    if len(s) % 2 != 0:
        s_new += s[l]
        t = s_new[::-1]
        return s_new + t[1:]
    return s_new + s_new[::-1]
