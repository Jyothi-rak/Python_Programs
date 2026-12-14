numbers = [10, 20, 30, 20, 40, 10, 50]

print("Original List:", numbers)

numbers.append(60)

print("After Append:", numbers)

numbers.remove(20)

print("After Remove:", numbers)



# Find duplicate elements

for num in set(numbers):
    if numbers.count(num) > 1:
        print("Duplicate:", num)