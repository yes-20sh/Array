# Print Elements of an Array in Reverse Order

arr = list(map(int, input("Enter the element in array : ").split()))

for idx in range(len(arr), 0, -1):
    print(arr[idx -1], end=", ")