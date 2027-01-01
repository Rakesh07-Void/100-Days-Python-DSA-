n = 7
matches = 0

while n > 1:
    if n % 2 == 0:
        matches = matches + n // 2
        n = n // 2
    else:
        matches = matches + (n - 1) // 2
        n = (n + 1) // 2

print(matches)
