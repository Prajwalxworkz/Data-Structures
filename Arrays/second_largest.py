# arr = [15, 8, 27, 4, 19]
# arr = [-10, -5, -20, -3]
arr = [5, 5, 5]
# arr = []

if not arr:
    print("Array is empty")
else:
    largest=float('-inf')
    second_largest=float('-inf')

    for i in arr:
        if i>largest:
            second_largest=largest
            largest=i
        elif i>second_largest and i<largest:
            second_largest=i

    if second_largest==float('-inf'):
        print("There is no second largest number present")
    else:
        print("Second largest:", second_largest)