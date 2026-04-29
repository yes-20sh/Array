# Calculate Sum and Product of Array Elements

arr = list(map(int, input("Enter the element in array : ").split()))

sum = 0
product = 1


for num in arr:
    sum += num
    product *= num 

print("Sum of all numbers : ", sum)
print("Product of all numbers : ", product)

