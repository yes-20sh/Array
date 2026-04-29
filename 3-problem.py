# Print Alternate Elements of an Array

arr = list(map(int, input("Enter the element in array : ").split()))

for idx in range(len(arr)):
    if idx % 2 == 0:
        print(arr[idx], end=", ")