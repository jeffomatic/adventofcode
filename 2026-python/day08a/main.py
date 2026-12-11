def solve(seed: str, pwstart: int, pwlen: int) -> str:
    s = seed
    n = 1
    while len(s) < (pwstart - 1 + pwlen):
        s += "".join(reversed(s[n - 1 : n - 1 + n]))
        n += 1
    return s[pwstart - 1 : pwstart - 1 + pwlen]


# seed = "abcde"
# pwstart = 60
# pwlen = 8

seed = "vfdshmpk"
pwstart = 1666
pwlen = 16

res = solve(seed, pwstart, pwlen)
print(res)
