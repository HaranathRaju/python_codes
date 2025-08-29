def func(s):
    n = len(s)
    for i in range(1, n + 1):
        if n % i == 0: 
            pattern = s[:i]
            if pattern * (n // i) == s:
                return pattern
    return s
print(func("abcabcabc"))   