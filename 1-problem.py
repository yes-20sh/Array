# Print Each Element and Its Index in an Array

arr = list(map(int, input("Enter the element in array : ").split()))

for index in range(len(arr)):
    print(f"Element : {arr[index]} Index : {index}")