# arr = [15, 8, 27, 4, 19]
# arr = [-10, -5, -20, -3]
# arr = [5, 5, 5]
arr = []

if not arr:
    print("Array is empty")
else:
    maxi = arr[0]

    for i in arr:
        if i>maxi:
            maxi=i

    print(maxi)