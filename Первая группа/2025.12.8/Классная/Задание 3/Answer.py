s = input().split()
save = []
for i in range(len(s)):
    word = list(s[i])
    l, r = 0, len(word) - 1
    while l < r:
        word[l], word[r] = word[r], word[l]
        l += 1
        r -= 1
    s[i] = "".join(word)

print(" ".join(s))