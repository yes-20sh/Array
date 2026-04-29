# Count Occurrences of a Target Number in an Array

arr = list(map(int, input("Enter the element in array : ").split()))

num = int(input("Enter the target number : "))

count = 0
# count = arr.count(target)

for n in arr:
    if num == n:
        count += 1

print(f"{num} is occur {count} in array")