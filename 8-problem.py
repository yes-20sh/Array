# Check if an Array is Sorted Forward, Backward or Not at All

arr = list(map(int, input("Enter the element in array : ").split()))

forward = True
backward = True

for i in range(len(arr) - 1):
    if arr[i] > arr[i + 1]:
        forward = False
    if arr[i] < arr[i + 1]:
        backward = False

if forward:
    print("Array is sorted in increasing order")
elif backward:
    print("Array is sorted in decreasing order")
else:
    print("Array is not sorted")