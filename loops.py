# find duplicate numbers and unique numbers

numbers = [10, 20, 10, 20, 30, 40, 50]
duplicates =[]
unique =[]

for num in numbers:
    if numbers.count(num) >1 and num not in duplicates:
        duplicates.append(num)
    elif numbers.count(num) == 1 and num not in unique:
        unique.append(num)
        

print(duplicates)
print(unique)


#Palindrome


words = ["madam", "python", "level", "hello" ]

for word in words:
    if word == word [::-1]:
        print (word, "is palindrome")
    else:
        print (word, "not palindrome")




num = int(input("Enter a number:"))

factorial = 1

for i in range(1, num +1):
            factorial *= i
        #print(f"Factorial of {num}:", factorial)

print(f"Factorial of {num}:", factorial)