symbol = input("Enter a character: ")
lines = int(input("Enter a number: "))

for i in range(1, lines + 1):
    for j in range(lines - i):
        print(' ', end='')
    for k in range(i):
        print(symbol, end=' ')
    print()
print("Merry Christmas!")



# symbol = input("Enter a character: ")
# height = int(input("Enter a number: "))

# for level in range(height):
#     start_pos = height - level - 1

#     for i in range(start_pos):
#         print(' ', end = ' ')

#         for i in range(level + 1):
#             print(symbol, end = ' ')

#         print()

# print("Merry Christmas")