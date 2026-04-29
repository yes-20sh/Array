# Create Two Arrays one for Odd Elements and one for Even Elements

arr = list(map(int, input("Enter the element in array : ").split()))

odd, even = [], []

for num in arr:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print("Even : ", even)
print("Odd : ", odd)