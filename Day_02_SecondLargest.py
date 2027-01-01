numbers = [10, 25, 5, 40, 15]

largest = second = 0

for num in numbers:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

print("Second largest number is:", second)
