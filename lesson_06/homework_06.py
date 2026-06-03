# task 1
text = input("Any random string: ")
unique_symbols = set(text)
print(len(unique_symbols) > 10)

# task 2
while True:
    word = input("Enter a word: ")

    if "H" in word.upper():
        print("Correct")
        break

    print("There is no letter 'h'. Try again.")

# task 3
lst1 = ['1', '2', 3, True, 'False', 5, '6', 7, 8, 'Python', 9, 0, 'Lorem Ipsum']
lst2 = [item for item in lst1 if type(item) == str]
print(lst2)

# task 4
numbers = [12, 23, 523, 556, 123, 9752, 44, 311, 90, 26328]

total = 0

for number in numbers:
    if number % 2 == 0:
        total += number

print(total)